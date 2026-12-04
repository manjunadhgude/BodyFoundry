"""S192803 cartilage source-deck topology and pressure-node provenance audit.
Usage: python benchmark_019.py KNEE015 KNEE016 KNEE019 BENCH016_JSON OUT_JSON [--export-static-nodes]
Static geometry, source input and exported solver values only. No physical deformation solve.
"""
import pathlib,sys,json,hashlib,zipfile,io,re,csv
import numpy as np
from scipy.io import loadmat
from scipy.spatial import cKDTree
import vtk
from vtk.util.numpy_support import numpy_to_vtk, vtk_to_numpy
src,prev,root,j16,out=map(pathlib.Path,sys.argv[1:6])
export_nodes='--export-static-nodes' in sys.argv
static_rows=[]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=json.loads((root/'manifest.json').read_text())
for item in manifest:
 p=root/pathlib.Path(item['entry']).name;assert sha(p)==item['sha256']
r16=json.loads(j16.read_text());assert r16['specimen']=='S192803'
F=np.array(r16['model_frame']['femur_local_to_model']);T=np.array(r16['model_frame']['tibia_local_to_model'])
def lines(name):return [l.strip() for l in (root/name).read_text().splitlines() if l.strip() and not l.lstrip().startswith('**')]
def active(name):return '\n'.join(lines(name)).upper()
main=active('S192803_MAIN_LAXITY_Passive_Flex.inp');props=active('PROPS-CART.inp');contact=active('CONTACT-INCLUSIONS-PFTF.inp');pairs=active('CONTACT-TF.inp');surfs=active('CART-FEMUR-TIBIA-ART-SURF.inp')
for name in ['CART1-FEMUR-S192803L_2.INP','CART2-TIBIA-S192803L_2.INP','PROPS-CART.INP','CONTACT-TF.INP','CONTACT-INCLUSIONS-PFTF.INP']:assert name in main
rigid={}
for l in lines('PROPS-CART.inp'):
 if l.upper().startswith('*RIGID BODY'):
  g=re.search(r'ELSET\s*=\s*([^,]+).*REF NODE\s*=\s*(\d+)',l,re.I);assert g
  rigid[g.group(1).strip()]=int(g.group(2))
assert rigid=={'CART-FEMUR':2050000,'CART-TIBIA-LAT':5130000,'CART-TIBIA-MED':5130001}
assert '*SURFACE, TYPE=ELEMENT, NAME=SURF-CART-TIBIA-LAT\nCART-TIBIA-LAT' in surfs
assert '*SURFACE, TYPE=ELEMENT, NAME=SURF-CART-TIBIA-MED\nCART-TIBIA-MED' in surfs
assert '*SURFACE, TYPE=ELEMENT, NAME=SURF-CART-FEMUR-ART\nCART-FEMUR' in surfs
assert pairs.count('MECHANICAL CONSTRAINT=PENALTY')==2 and 'PRESSURE-OVERCLOSURE=TABULAR' in contact
assert '*ELASTIC, TYPE=ISO\n12,        0.45' in props
params={k:float(re.search(k+r'\s*=\s*([0-9.]+)',contact).group(1)) for k in ['PRESS_OVER_F','PRESS_OVER_S1','PRESS_OVER_S2']}
p1=params['PRESS_OVER_F'];p2=p1*params['PRESS_OVER_S1'];p3=p2*params['PRESS_OVER_S2']
law=np.array([[-.01,0],[0,1e-7],[.05,p1],[.1,p2],[.2,p3]])
# Parse active C3D8R node and element tables with continued connectivity lines.
def parse(name):
 nodes={};els={};mode=None;current=None;pending=[]
 for l in lines(name):
  if l.startswith('*'):
   assert not pending
   if l.upper().startswith('*NODE'):mode='n'
   elif l.upper().startswith('*ELEMENT'):
    assert 'C3D8R' in l.upper()
    current=re.search(r'ELSET\s*=\s*(.+)',l,re.I).group(1).strip();els[current]=[];mode='e'
   else:mode=None
   continue
  if mode=='n':
   a=[x.strip() for x in l.split(',') if x.strip()];assert len(a)==4
   n=int(a[0]);assert n not in nodes;nodes[n]=[float(x) for x in a[1:]]
  if mode=='e':
   pending.extend(int(x.strip()) for x in l.split(',') if x.strip())
   assert len(pending)<=9
   if len(pending)==9:
    els[current].append(pending);pending=[]
 assert not pending
 return nodes,{k:np.array(v,dtype=np.int64) for k,v in els.items()}
nodes,els=parse('CART2-TIBIA-S192803L_2.inp');fn,fe=parse('CART1-FEMUR-S192803L_2.inp')
oldn,olde=parse('CART2-TIBIA-S192803L.inp')
assert set(nodes)==set(oldn)
node_delta=max(float(np.linalg.norm(np.array(nodes[k])-np.array(oldn[k]))) for k in nodes)
variant={}
for k,e in els.items():
 a=e[np.argsort(e[:,0])];b=olde[k][np.argsort(olde[k][:,0])]
 assert np.array_equal(a[:,0],b[:,0])
 variant[k]={'same_element_ids':True,'same_node_sets_per_element':bool(np.array_equal(np.sort(a[:,1:],axis=1),np.sort(b[:,1:],axis=1))),'same_ordered_connectivity':bool(np.array_equal(a,b))}
del oldn,olde
assert len(set(nodes)&set(fn))==0
# Hex face ordering per Abaqus solid element documentation.
faceidx=np.array([[0,1,2,3],[4,7,6,5],[0,4,5,1],[1,5,6,2],[2,6,7,3],[3,7,4,0]])
# Natural coordinate signs, center & 8 Gauss-point orientation audit, not solver-quality certification.
sign=np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]],float)
gauss=np.vstack((np.zeros((1,3)),sign/np.sqrt(3)))
def vtkmesh(v,tri):
 p=vtk.vtkPoints();p.SetData(numpy_to_vtk(np.ascontiguousarray(v),deep=True));c=vtk.vtkCellArray()
 for f in tri:
  c.InsertNextCell(3)
  for idx in f:c.InsertCellPoint(int(idx))
 s=vtk.vtkPolyData();s.SetPoints(p);s.SetPolys(c);return s
def geometry(n,el):
 labels=np.array(sorted(n));xyz=np.array([n[x] for x in labels])
 e=el[:,1:];i=np.searchsorted(labels,e);assert np.array_equal(labels[i],e)
 assert len(np.unique(el[:,0]))==len(el)
 xyz8=xyz[i];dets=[]
 for u in gauss:
  d=np.empty((8,3))
  for a in range(3):
   others=[j for j in range(3) if j!=a]
   d[:,a]=sign[:,a]*np.prod(1+sign[:,others]*u[others],axis=1)/8
  dets.append(np.linalg.det(np.einsum('nki,kj->nij',xyz8,d)))
 det=np.asarray(dets)
 faces=e[:,faceidx].reshape(-1,4);sort=np.sort(faces,axis=1)
 _,first,ct=np.unique(sort,axis=0,return_index=True,return_counts=True)
 boundary=faces[first[ct==1]];surf_ids=np.unique(boundary)
 v=np.array([n[x] for x in surf_ids]);q=np.searchsorted(surf_ids,boundary)
 # Quad split is a stated triangulation approximation, not Abaqus nodal contact area.
 tri=np.vstack([q[:,[0,1,2]],q[:,[0,2,3]]])
 a,b,c=(v[tri[:,j]] for j in range(3));area=np.linalg.norm(np.cross(b-a,c-a),axis=1)/2
 lump=np.zeros(len(v));np.add.at(lump,tri.ravel(),np.repeat(area/3,3))
 ed=np.sort(np.vstack([q[:,[0,1]],q[:,[1,2]],q[:,[2,3]],q[:,[3,0]]]),axis=1);ed,ect=np.unique(ed,axis=0,return_counts=True)
 return dict(elements=len(el),volume_nodes=len(np.unique(e)),exterior_quads=len(boundary),exterior_nodes=len(surf_ids),nonmanifold_volume_faces=int(np.sum(ct>2)),boundary_edge_incidence_not_two=int(np.sum(ect!=2)),surface_triangles=len(tri),zero_area_triangles=int(np.sum(area<1e-12)),approx_surface_area_mm2=float(area.sum()),center_jacobian_min_mm3=float(det[0].min()),elements_nonpositive_center_jacobian=int(np.sum(det[0]<=0)),elements_nonpositive_any_sampled_jacobian=int(np.sum(np.any(det<=0,axis=0)))),surf_ids,v,q,tri,lump,ed
meshes={}
ms={}
for name,el in dict(els,**fe).items():
 n=fn if name=='CART-FEMUR' else nodes
 ms[name]=geometry(n,el);meshes[name]=ms[name][0]
 print(name,ms[name][0],flush=True)
zpath=src/'zenodo-results.zip';assert hashlib.md5(zpath.read_bytes()).hexdigest()=='7dcbdce277657e0e8190778ae46aba32'
z=zipfile.ZipFile(zpath)
def mat(n):return loadmat(io.BytesIO(z.read('Results/MRI-KLA/MAT/PFLEX.odb_'+n+'.mat')),simplify_cells=True)
p=mat('ContactPressureMap');d=mat('GSDynamics');a=mat('ContactArea')
TG=np.moveaxis(d['GCS_to_TCS_TransMat'],-1,0)
# Source reference coordinates vs MRI cartilage surfaces.
mri=json.loads((src/'manifest.json').read_text())
def mri_surface(key):
 e=next(x for x in mri['geometry'] if pathlib.Path(x['archive_entry']).name==f'S192803_L_knee_{key}_smooth.stl')
 path=src/pathlib.Path(e['archive_entry']).name;assert sha(path)==e['sha256']
 r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update();s=vtk.vtkPolyData();s.DeepCopy(r.GetOutput());return s
def locator(s):
 l=vtk.vtkStaticCellLocator();l.SetDataSet(s);l.BuildLocator();return l
def distances(v,l):
 q=[0.,0.,0.];cell=vtk.reference(0);sub=vtk.reference(0);dis=vtk.reference(0.0);result=[]
 for x in v:
  l.FindClosestPoint(x,q,cell,sub,dis);result.append(np.sqrt(float(dis)))
 return np.array(result)
def stats(x):return dict(n=len(x),median_mm=float(np.median(x)),p95_mm=float(np.quantile(x,.95)),max_mm=float(x.max()),within_1mm_fraction=float(np.mean(x<=1)))
def sample(v,n=5000):
 rng=np.random.default_rng(1901);return v[rng.choice(len(v),min(n,len(v)),replace=False)]
mapping={}
for name,side,key in [('CART-TIBIA-MED','MED','Tibia_cartilage_med'),('CART-TIBIA-LAT','LAT','Tibial_cartilage_lat'),('CART-FEMUR',None,'Femur_Cartilage')]:
 meta,sids,v,q,tri,lump,ed=ms[name]
 raw=mri_surface(key);loc=locator(raw);locfe=locator(vtkmesh(v,tri))
 geom=dict(fe_boundary_to_mri=stats(distances(sample(v),loc)),mri_to_fe_boundary=stats(distances(sample(vtk_to_numpy(raw.GetPoints().GetData())),locfe)))
 if side is None:
  mapping[name]=geom;continue
 ids=p[side+'_Node_Numbers'].astype(np.int64);cp=p[side+'_CP']
 assert len(np.unique(ids))==len(ids)
 si=set(sids.tolist());ii=set(ids.tolist());vol=set(np.unique(els[name][:,1:]).tolist())
 geom.update(dict(exported_ids=len(ids),ids_present_in_volume=len(ii&vol),ids_on_reconstructed_free_boundary=len(ii&si),free_boundary_missing_from_export=len(si-ii),export_ids_not_on_free_boundary=len(ii-si),exact_boundary_set_match=ii==si))
 assert ii<=vol
 # Peak label is from final saved node order; earlier frame spatial identity is unverified.
 peak=np.unravel_index(cp.argmax(),cp.shape);pid=int(ids[peak[1]]);pt=np.array(nodes[pid]);idx=np.searchsorted(sids,pid)
 peakd=dict(frame=int(peak[0]),final_label_id=pid,raw_value=float(cp[peak]),fold_over_last_tabulated_pressure=float(cp[peak]/p3),source_ref_xyz_mm=pt.tolist(),source_tibia_local_xyz_mm=(np.linalg.inv(T)@np.r_[pt,1.])[:3].tolist(),mri_surface_distance_mm=float(distances(pt[None,:],loc)[0]),raw_pressure_at_same_export_column_last_frame=float(cp[-1,peak[1]]))
 if idx<len(sids) and sids[idx]==pid:
  neigh=np.unique(ed[(ed==idx).any(1)]);neigh=neigh[neigh!=idx];nd=sids[neigh]
  col={int(n):i for i,n in enumerate(ids)}
  ncols=[col[int(n)] for n in nd if int(n) in col]
  nv=cp[peak[0],ncols]
  peakd.update(dict(edge_neighbors=len(neigh),edge_neighbors_with_exported_values=len(ncols),neighbor_raw_pressure_range=[float(nv.min()),float(nv.max())] if len(nv) else None,edge_length_mm_range=[float(np.linalg.norm(v[neigh]-v[idx],axis=1).min()),float(np.linalg.norm(v[neigh]-v[idx],axis=1).max())],triangulated_boundary_lumped_area_mm2=float(lump[idx])))
 # All-frame final label is exactly the final frame; calculate final frame nonzero spatial coverage.
 cv=np.array([nodes[int(i)] for i in ids]);positive=cp[-1]>0
 if export_nodes:
  static_rows.extend([[side,int(i),*xyz.tolist(),float(value)] for i,xyz,value in zip(ids,cv,cp[-1])])
 geom.update(dict(export_node_to_mri=stats(distances(sample(cv),loc)),peak_column_diagnostic=peakd,final_frame_positive_nodes=int(positive.sum()),final_frame_positive_reference_bounds_mm=np.column_stack((cv[positive].min(0),cv[positive].max(0))).tolist()))
 mapping[name]=geom
 print(name,geom,flush=True)
report=dict(specimen='S192803',source='https://zenodo.org/records/10416664',source_results='https://zenodo.org/records/10521352',manifest=manifest,benchmark016_sha256=sha(j16),source_deck={'active_cartilage_rigid_body_reference_nodes':rigid,'material_card_E_N_per_mm2':12,'material_card_poisson':.45,'material_card_density_model_units':1.81e-8,'contact_penalty':True,'pressure_overclosure_table_mm_N_per_mm2':law.tolist(),'friction_coefficient':.03,'contact_damping_coefficient':.001,'classification':'Rigid cartilage geometry + compliant penalty pressure-overclosure; no cartilage strain/deformation solution in supplied active deck. Material card does not override rigid-body assignment. Source deck intended for PFLEX; exact ODB/deck hash correspondence not supplied.'},tibia_variant_checks={'max_node_position_difference_mm':node_delta,'element_comparison':variant},mesh_topology=meshes,pressure_node_mapping=mapping,limitations='Static final exported node IDs mapped to source geometry; no per-frame node-label histories to validate earlier frame ordering, so peak coordinates conditional and no time-resolved spatial pressure heatmap certified. Raw pressure values retained without clipping or interpretation as tissue stress. Node positions native reference, not deformed configurations. Approximate triangulated surface metrics, not contact area, solver integration weights or clinical loads. No tissue model or pressure validation; no production APK changes.')
out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')

if export_nodes:
 assert len(static_rows)==30148
 with out.with_name('benchmark_019_static_node_map.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['compartment','node_id','reference_x_mm','reference_y_mm','reference_z_mm','final_export_raw_CPRESS']);w.writerows(static_rows)
