"""Cross-check rigid bone crossings on the authors' cropped FE bone meshes.
Usage: python benchmark_017_bone_crosscheck.py KNEE016 BENCHMARK016_JSON BENCHMARK017_FULL_JSON OUT_JSON
Geometry comparison only, not independent anatomy/pose validation.
"""
import pathlib,sys,json,hashlib
import vtk,numpy as np
root,j16,j17,out=map(pathlib.Path,sys.argv[1:])
r16=json.loads(j16.read_text());r17=json.loads(j17.read_text())
assert r16['specimen']==r17['specimen']=='S192803'
assert hashlib.sha256(j16.read_bytes()).hexdigest()==r17['benchmark016_sha256']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def mesh(name):
 p=root/name;assert sha(p)==r16['source_input_hashes'][name]
 nodes={};tri=[];mode=''
 for line in p.read_text().splitlines():
  line=line.strip()
  if line.startswith('**') or not line:continue
  if line.startswith('*'):
   mode='n' if line.upper().startswith('*NODE') else 'e' if line.upper().startswith('*ELEMENT,TYPE=R3D3') else '';continue
  z=line.split(',')
  if mode=='n':nodes[int(z[0])]=[float(v) for v in z[1:4]]
  if mode=='e':tri.append([int(v) for v in z[1:4]])
 pts=vtk.vtkPoints();pts.SetDataTypeToDouble();idx={}
 for n,v in nodes.items():idx[n]=pts.InsertNextPoint(v)
 cs=vtk.vtkCellArray()
 for face in tri:
  cs.InsertNextCell(3)
  for n in face:cs.InsertCellPoint(idx[n])
 s=vtk.vtkPolyData();s.SetPoints(pts);s.SetPolys(cs);return s
f=mesh('BONE1-FEMUR-S192803L.inp');t=mesh('BONE2-TIBFIB-S192803L.inp')
def mat(P):
 m=vtk.vtkMatrix4x4()
 for i in range(4):
  for j in range(4):m.SetElement(i,j,P[i,j])
 return m
c=vtk.vtkCollisionDetectionFilter();c.SetInputData(0,f);c.SetInputData(1,t);c.SetMatrix(0,mat(np.eye(4)));c.SetBoxTolerance(0);c.SetCellTolerance(0);c.SetCollisionModeToAllContacts()
def run(P):
 c.SetMatrix(1,mat(P));c.Update()
 n=int(c.GetNumberOfContacts())
 # Face-center bounds of fixed femur contact cells (not exact intersection region).
 bounds=None
 if n:
  ids=c.GetContactCells(0)
  centers=[]
  for i in set(int(ids.GetValue(j)) for j in range(ids.GetNumberOfValues())):
   cell=f.GetCell(i);centers.append(np.mean([f.GetPoint(cell.GetPointId(j)) for j in range(cell.GetNumberOfPoints())],axis=0))
  bounds=np.column_stack((np.min(centers,axis=0),np.max(centers,axis=0))).tolist()
 return n,bounds
baseline=run(np.eye(4))
rr=[]
for trial in r17['trials']:
 for r in trial['records']:
  n,b=run(np.array(r['tibia_native_to_femur_fixed_world']))
  rr.append(dict(file=trial['file'],row_index=r['row_index'],flexion_deg=r['tf_deg_mm'][0],raw_mri_bone_crossings=r['pairs']['Femur--Tibia']['crossing_pairs'],source_fe_bone_crossings=n,source_fe_femur_crossing_face_center_bounds_mm=b))
  print(round(r['tf_deg_mm'][0],1),rr[-1]['raw_mri_bone_crossings'],n,flush=True)
summary=dict(poses=len(rr),raw_mri_positive=sum(r['raw_mri_bone_crossings']>0 for r in rr),source_fe_positive=sum(r['source_fe_bone_crossings']>0 for r in rr),both_positive=sum(r['raw_mri_bone_crossings']>0 and r['source_fe_bone_crossings']>0 for r in rr),raw_only=sum(r['raw_mri_bone_crossings']>0 and r['source_fe_bone_crossings']==0 for r in rr),source_fe_only=sum(r['source_fe_bone_crossings']>0 and r['raw_mri_bone_crossings']==0 for r in rr))
out.write_text(json.dumps(dict(specimen='S192803',source_fe_reference_crossing_pairs=baseline[0],summary=summary,records=rr,limits='Source FE and MRI share geometry provenance; neither independent anatomy validation nor running the finite-element model. Both models replay identical candidate rigid transforms. Counts depend on mesh resolution.'),indent=2,allow_nan=False)+'\n')
print(summary)
