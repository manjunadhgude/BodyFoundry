"""Collision-free rigid joint translation candidates on actual BodyFoundry V20 surfaces.
NOT physiological joint kinematics or an exercise coaching algorithm.
Usage: python benchmark_011.py V20_SOURCE_ZIP RIG_RUNTIME OUTPUT_JSON
"""
import sys,pathlib,zipfile,json,base64,tempfile,shutil,subprocess,hashlib,itertools
import numpy as np
from scipy.spatial.transform import Rotation
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
source,runtime,out=map(pathlib.Path,sys.argv[1:]);runtime=runtime.resolve()
shutil.copyfile(pathlib.Path(__file__).with_suffix('.mjs'),runtime/'benchmark_011.mjs')
with zipfile.ZipFile(source) as z:data=z.read('assets/anatomy-data.js')
s=data.decode();items={x['name']:x for x in json.loads(s[s.index('=[')+1:s.rindex(';')])}
def decode(n):
    x=items[n];return np.frombuffer(base64.b64decode(x['v']),dtype='<f4').reshape(-1,3).astype(float),np.frombuffer(base64.b64decode(x['i']),dtype='<u4').reshape(-1,3).astype(np.int64)
with tempfile.TemporaryDirectory() as td:
    td=pathlib.Path(td);(td/'data.js').write_bytes(data)
    subprocess.run(['node',str(runtime/'benchmark_011.mjs'),str(td/'data.js'),str(td/'rig.json')],check=True,cwd=runtime)
    rig=json.loads((td/'rig.json').read_text())
idx={x['name']:x['idx'] for x in rig['items']};geometry={n:decode(n) for n in idx}
def poly(v,f):
    p=vtk.vtkPoints();p.SetData(numpy_to_vtk(v,deep=True));c=vtk.vtkCellArray()
    c.SetCells(len(f),numpy_to_vtkIdTypeArray(np.column_stack([np.full(len(f),3,dtype=np.int64),f]).ravel(),deep=True))
    q=vtk.vtkPolyData();q.SetPoints(p);q.SetPolys(c);return q
def pointpoly(v):
    p=vtk.vtkPoints();p.SetData(numpy_to_vtk(v,deep=True));q=vtk.vtkPolyData();q.SetPoints(p);return q
def closed(v,f):
    _,i=np.unique(v,axis=0,return_inverse=True);f=i[f]
    es=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),axis=1)
    _,counts=np.unique(es,axis=0,return_counts=True);return bool((counts==2).all())
def inside(points,surface):
    q=vtk.vtkSelectEnclosedPoints();q.SetInputData(pointpoly(points));q.SetSurfaceData(surface);q.SetTolerance(1e-7);q.Update()
    return int(vtk_to_numpy(q.GetOutput().GetPointData().GetArray('SelectedPoints')).sum())
def min_vertex_surface(points,surface):
    sdf=vtk.vtkImplicitPolyDataDistance();sdf.SetInput(surface)
    return min(abs(sdf.EvaluateFunction(p)) for p in points)
def unit(v):return v/np.linalg.norm(v)
def pose_geometry(m,n):
    v,f=geometry[n];a=m[idx[n]];return v@a[:3,:3].T+a[:3,3],f
def transform_matrices(a):return np.array(a).reshape(-1,4,4).transpose(0,2,1)
def collision_fn(fem,tib):
    obj=vtk.vtkCollisionDetectionFilter();obj.SetInputData(0,fem);obj.SetInputData(1,tib)
    I=vtk.vtkMatrix4x4();I.Identity();M=vtk.vtkMatrix4x4();M.Identity()
    obj.SetMatrix(0,I);obj.SetMatrix(1,M);obj.SetBoxTolerance(0);obj.SetCellTolerance(0);obj.SetCollisionModeToAllContacts()
    def count(d,R=None):
        R=np.eye(3) if R is None else R
        for i,x in enumerate(d):
            M.SetElement(i,3,float(x))
            for j in range(3):M.SetElement(i,j,float(R[i,j]))
        obj.Update();return int(obj.GetNumberOfContacts())
    return count
def find_along(count,direction,max_mm=60):
    # Discrete rays only. No claim that this finds global minimum or all feasible gaps.
    if count(np.zeros(3))==0:return np.zeros(3)
    for mm in np.arange(2,max_mm+1,2):
        if count(direction*mm/1000)==0:
            lo=(mm-2)/1000;hi=mm/1000
            for _ in range(12):
                mid=(lo+hi)/2
                if count(direction*mid)==0:hi=mid
                else:lo=mid
            return direction*hi
    return None
def evaluate(m,side,d,base,R=None,knee=None,ankle=None):
    R=np.eye(3) if R is None else R
    knee=np.zeros(3) if knee is None else knee
    ankle=np.zeros(3) if ankle is None else ankle
    move=lambda v:v@R.T+d
    kdelta=move(knee)-knee;adelta=move(ankle)-ankle
    suffix=side.lower();fv,ff=pose_geometry(m,'Femur.'+suffix);tv,tf=pose_geometry(m,'Tibia.'+suffix);pv,pf=pose_geometry(m,'Patella.'+suffix)
    f=poly(fv,ff);t=poly(move(tv),tf);p=poly(move(pv),pf)
    return dict(shift_mm=float(np.linalg.norm(kdelta)*1000),translation_mm=(kdelta*1000).tolist(),
                femur_tibia_triangle_crossings=collision_fn(f,t)(np.zeros(3)),femur_patella_triangle_crossings=collision_fn(f,p)(np.zeros(3)),
                tibia_vertices_inside_femur=inside(move(tv),f),femur_vertices_inside_tibia=inside(fv,t),
                minimum_sampled_vertex_surface_gap_mm=1000*min(min_vertex_surface(move(tv),f),min_vertex_surface(fv,t)),
                knee_anchor_separation_mm=float(np.linalg.norm(kdelta)*1000),distal_anchor_shift_mm=float(np.linalg.norm(adelta)*1000),
                femur_tibia_relative_rotation_change_deg=float(np.degrees(Rotation.from_matrix(R).magnitude())))
for n,(v,f) in geometry.items():
    assert closed(v,f),n
def anchored_search(count,knee,ankle):
    length=np.linalg.norm(knee-ankle);u=unit(knee-ankle)
    ref=np.array([1.,0,0]) if abs(u[0])<.9 else np.array([0.,0,1.])
    e=unit(ref-u*np.dot(ref,u));f=np.cross(u,e)
    def candidate(arc,v):
        theta=arc/length
        newu=u*np.cos(theta)+v*np.sin(theta)
        R=Rotation.from_rotvec(unit(np.cross(u,v))*theta).as_matrix()
        newk=ankle+length*newu
        shift=newk-R@knee
        assert np.linalg.norm(R@ankle+shift-ankle)<1e-9
        return shift,R
    best=None;radius=.060
    for az in np.linspace(0,2*np.pi,16,endpoint=False):
        v=e*np.cos(az)+f*np.sin(az)
        for mm in np.arange(2,min(60,np.ceil(radius*1000/2)*2)+1,2):
            d,R=candidate(mm/1000,v)
            if count(d,R)==0:
                lo=(mm-2)/1000;hi=mm/1000
                for _ in range(12):
                    mid=(lo+hi)/2;d,R=candidate(mid,v)
                    if count(d,R)==0:hi=mid
                    else:lo=mid
                if hi<radius or best is None:
                    radius=hi;best=candidate(hi,v)
                break
    return best
results=[]
for pose in rig['poses']:
    m=transform_matrices(pose['matrices'])
    for side in ['L','R']:
        s=side.lower();knee=np.array(pose['world'][side+'shin']);ankle=np.array(pose['world'][side+'foot']);fv,ff=pose_geometry(m,'Femur.'+s);tv,tf=pose_geometry(m,'Tibia.'+s)
        f=poly(fv,ff);t=poly(tv,tf);count=collision_fn(f,t)
        base=count(np.zeros(3))
        # Orthogonal coordinate frame tied to tibia orientation, not a measured anatomical axis.
        A=m[idx['Tibia.'+s]][:3,:3];distal=unit(np.array(pose['world'][side+'foot'])-np.array(pose['world'][side+'shin']))
        directions=[unit(A@np.array(p,dtype=float)) for p in itertools.product([-1,0,1],repeat=3) if p!=(0,0,0)]
        one=find_along(count,distal)
        # Only search up to best current radius along the next ray, for speed.
        best=one
        for direction in directions:
            limit=60 if best is None else min(60,int(np.ceil(np.linalg.norm(best)*1000/2)*2))
            candidate=find_along(count,direction,limit)
            if candidate is not None and (best is None or np.linalg.norm(candidate)<np.linalg.norm(best)):best=candidate
        row=dict(phase=pose['phase'],side=side,baseline=evaluate(m,side,np.zeros(3),base,knee=knee,ankle=ankle))
        for name,d in [('distal_only',one),('direction_search',best)]:
            row[name]=None if d is None else evaluate(m,side,d,base,knee=knee,ankle=ankle)
            if row[name] is not None:assert row[name]['femur_tibia_triangle_crossings']==0
        anchored=anchored_search(count,knee,ankle)
        row['fixed_ankle_arc_search']=None if anchored is None else evaluate(m,side,anchored[0],base,R=anchored[1],knee=knee,ankle=ankle)
        if anchored is not None:
            assert row['fixed_ankle_arc_search']['femur_tibia_triangle_crossings']==0
            assert row['fixed_ankle_arc_search']['distal_anchor_shift_mm']<1e-5
        results.append(row)
        print(pose['phase'],side,base,None if best is None else np.linalg.norm(best)*1000,flush=True)
result=dict(mesh_sha256=hashlib.sha256(data).hexdigest(),poses=11,legs=2,tests=len(results),ray_search_max_mm=60,ray_step_mm=2,direction_count=27,anchored_azimuth_count=16,rows=results,limit='Geometric translation and anchored rigid rotation candidates on generic atlas bones, no anatomical coordinate validation. Removal of surface crossings does not prove physical contact or valid joint trajectory. Translation moves distal anchor; anchored rotation preserves it by construction but still separates original knee anchor and changes relative orientation; cartilage and ligaments not solved. No patient-specific metrics or release.')
out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
