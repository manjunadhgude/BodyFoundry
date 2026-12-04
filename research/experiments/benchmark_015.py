"""Audit co-specimen S192803 MRI meshes and measured passive kinematics.
Usage: python benchmark_015.py INPUT_DIRECTORY OUTPUT_JSON
No transform between MRI and tracked coordinates is assumed; no exercise or tissue prediction.
"""
import pathlib,sys,json,hashlib
import numpy as np
import vtk
from vtk.util.numpy_support import vtk_to_numpy
from openpyxl import load_workbook
root,out=map(pathlib.Path,sys.argv[1:])
manifest=json.loads((root/'manifest.json').read_text())
assert manifest['specimen']=='S192803'
def read(e):
    p=root/pathlib.Path(e['archive_entry']).name
    assert hashlib.sha256(p.read_bytes()).hexdigest()==e['sha256'],p
    r=vtk.vtkSTLReader();r.SetFileName(str(p));r.MergingOn();r.Update()
    s=vtk.vtkPolyData();s.DeepCopy(r.GetOutput());assert s.GetNumberOfCells()>0
    return s
def pts(s):return vtk_to_numpy(s.GetPoints().GetData()).astype(float)
def audit(s):
    v=pts(s);f=vtk_to_numpy(s.GetPolys().GetConnectivityArray()).reshape(-1,3).astype(np.int64)
    es=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),axis=1)
    _,counts=np.unique(es,axis=0,return_counts=True)
    a,b,c=(v[f[:,i]] for i in range(3));areas=np.linalg.norm(np.cross(b-a,c-a),axis=1)/2
    volume=float(np.sum(np.einsum('ij,ij->i',a,np.cross(b,c)))/6)
    boundary=int((counts==1).sum());nonm=int((counts>2).sum())
    return dict(vertices=len(v),triangles=len(f),bounds_mm=np.array(s.GetBounds()).reshape(3,2).tolist(),boundary_edges=boundary,nonmanifold_edges=nonm,zero_area_triangles=int((areas<1e-12).sum()),surface_area_mm2=float(areas.sum()),oriented_volume_mm3=(volume if boundary==0 and nonm==0 else None))
def sample_distance(a,b,n=3000):
    v=pts(a);v=v[np.linspace(0,len(v)-1,min(n,len(v)),dtype=int)]
    loc=vtk.vtkStaticCellLocator();loc.SetDataSet(b);loc.BuildLocator()
    q=[0.,0.,0.];cell=vtk.reference(0);sub=vtk.reference(0);dist=vtk.reference(0.)
    ds=[]
    for x in v:
        loc.FindClosestPoint(x,q,cell,sub,dist);ds.append(np.sqrt(float(dist)))
    ds=np.array(ds)
    return dict(samples=len(ds),min_mm=float(ds.min()),p05_mm=float(np.quantile(ds,.05)),median_mm=float(np.median(ds)),within_1mm=int((ds<=1).sum()),within_2mm=int((ds<=2).sum()))
def collisions(a,b):
    c=vtk.vtkCollisionDetectionFilter();c.SetInputData(0,a);c.SetInputData(1,b)
    I=vtk.vtkMatrix4x4();I.Identity();J=vtk.vtkMatrix4x4();J.Identity()
    c.SetMatrix(0,I);c.SetMatrix(1,J);c.SetBoxTolerance(0);c.SetCellTolerance(0);c.SetCollisionModeToAllContacts();c.Update()
    return int(c.GetNumberOfContacts())
def transform(s,d):
    t=vtk.vtkTransform();t.Translate(*d);q=vtk.vtkTransformPolyDataFilter();q.SetInputData(s);q.SetTransform(t);q.Update()
    r=vtk.vtkPolyData();r.DeepCopy(q.GetOutput());return r
# Test collision and closest point calculations on two synthetic disjoint cubes.
def cube(x):
    c=vtk.vtkCubeSource();c.SetCenter(x,0.,0.);c.SetXLength(1);c.SetYLength(1);c.SetZLength(1)
    f=vtk.vtkTriangleFilter();f.SetInputConnection(c.GetOutputPort());f.Update()
    r=vtk.vtkPolyData();r.DeepCopy(f.GetOutput());return r
assert collisions(cube(0),cube(2))==0 and collisions(cube(0),cube(.7))>0
assert abs(sample_distance(cube(0),cube(2))['min_mm']-1)<1e-6
meshes={pathlib.Path(e['archive_entry']).stem.removeprefix('S192803_L_knee_').removesuffix('_smooth'):read(e) for e in manifest['geometry']}
assert len(meshes)==12
audit_results={}
for k,s in sorted(meshes.items()):
    audit_results[k]=audit(s);print('mesh',k,audit_results[k]['triangles'],audit_results[k]['boundary_edges'],audit_results[k]['nonmanifold_edges'],flush=True)
pairs=[('Femur','Tibia'),('Femur','Femur_Cartilage'),('Tibia','Tibia_cartilage_med'),('Tibia','Tibial_cartilage_lat'),('Femur_Cartilage','Tibia_cartilage_med'),('Femur_Cartilage','Tibial_cartilage_lat'),('Femur_Cartilage','Medial_Meniscus'),('Femur_Cartilage','Lateral_Meniscus'),('Tibia_cartilage_med','Medial_Meniscus'),('Tibial_cartilage_lat','Lateral_Meniscus')]
pairs += [(lig,bone) for lig in ('ACL','PCL','MCL','LCL') for bone in ('Femur','Tibia')]
pair_results=[]
for x,y in pairs:
    a,b=meshes[x],meshes[y]
    row=dict(a=x,b=y,a_to_b=sample_distance(a,b),b_to_a=sample_distance(b,a),triangle_crossing_pairs=collisions(a,b))
    pair_results.append(row);print('pair',x,y,row['triangle_crossing_pairs'],round(row['a_to_b']['min_mm'],3),flush=True)
# Artificial translation along vector between mesh bounding-box centers, not anatomical or clinical axis.
# This deliberately perturbs MRI co-registered reference geometry while keeping all moving meshes rigid.
center=lambda s:np.array(s.GetCenter())
axis=center(meshes['Femur'])-center(meshes['Tibia']);axis/=np.linalg.norm(axis)
sweep=[]
for delta in [-3.,-1.,0.,1.,3.]:
    row={'femur_translation_proxy_mm':delta,'pairs':[]}
    for x,y in [('Femur','Tibia'),('Femur_Cartilage','Tibia_cartilage_med'),('Femur_Cartilage','Tibial_cartilage_lat')]:
        a=transform(meshes[x],axis*delta);b=meshes[y]
        row['pairs'].append(dict(a=x,b=y,triangle_crossing_pairs=collisions(a,b),sampled_a_to_b=sample_distance(a,b)))
    sweep.append(row);print('sweep',delta,[x['triangle_crossing_pairs'] for x in row['pairs']],flush=True)
# Read measured kinematic tables. Never equate MRI scanner coordinates to these joint coordinates.
motion=[]
for e in manifest['filtered_motion']:
    path=root/pathlib.Path(e['archive_entry']).name
    assert hashlib.sha256(path.read_bytes()).hexdigest()==e['sha256']
    w=load_workbook(path,read_only=True,data_only=True);s=w.active;it=s.values;header=list(next(it))
    a=np.array([[np.nan if v is None else float(v) for v in r] for r in it]);w.close()
    assert a.shape[1]==25 and np.isfinite(a[:,:19]).all() and (np.diff(a[:,0])>0).all()
    row={'file':path.name,'rows':len(a),'time_range_s':[float(a[0,0]),float(a[-1,0])],'columns':header,'ranges':{k:[float(np.nanmin(a[:,i])),float(np.nanmax(a[:,i]))] for i,k in enumerate(header) if np.isfinite(a[:,i]).any()},'missing_counts':dict(zip(header,(~np.isfinite(a)).sum(axis=0).tolist()))}
    motion.append(row);print('motion',path.name,len(a),row['ranges']['TF F(+)E'],flush=True)
summary=dict(source_doi='10.5061/dryad.zkh1893gw',mirror='https://zenodo.org/records/10521352',specimen='S192803',source_manifest=manifest,mesh_audit=audit_results,reference_pairs=pair_results,translation_proxy_axis_scanner_frame=axis.tolist(),rigid_translation_sweep=sweep,measured_passive_motion=motion,limits='All MRI surfaces in same native scan frame. Measured passive kinematics in dataset joint frames; registration to MRI not established. Surface crossing counts are not physical pressure, containment, clinical injury or attachment validation. Native MRI geometry is not a validated exercise pose. No materials, forces or tissue deformation solved.')
out.write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n')
