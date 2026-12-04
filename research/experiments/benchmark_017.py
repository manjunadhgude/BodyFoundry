"""Measured TF pose replay on rigid native MRI meshes, specimen S192803.
Usage: python benchmark_017.py KNEE015 BENCHMARK016_JSON OUTPUT_JSON
No physical contact or stress simulation; research-only.
"""
import pathlib,sys,json,hashlib
import numpy as np
import vtk
from vtk.util.numpy_support import vtk_to_numpy
from scipy.spatial.transform import Rotation
from openpyxl import load_workbook

root,j16,out=map(pathlib.Path,sys.argv[1:])
manifest=json.loads((root/'manifest.json').read_text())
r16=json.loads(j16.read_text())
assert manifest['specimen']==r16['specimen']=='S192803'
F=np.array(r16['model_frame']['femur_local_to_model'])
T=np.array(r16['model_frame']['tibia_local_to_model'])
Ti=np.linalg.inv(T);Fi=np.linalg.inv(F)
I=np.eye(4)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def inverse(k):
 a,b,c=np.deg2rad(k[:3]);b,c=-b,-c
 R=Rotation.from_rotvec([-a,0,0]).as_matrix()@Rotation.from_rotvec([0,-b,0]).as_matrix()@Rotation.from_rotvec([0,0,-c]).as_matrix()
 A=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],R[:,2]])
 P=np.eye(4);P[:3,:3]=R;P[:3,3]=np.linalg.solve(A,[-k[3],k[4],k[5]])
 return P
def forward(P):
 R,t=P[:3,:3],P[:3,3];a=np.arctan2(R[1,2],R[2,2])
 b=np.arccos(np.clip(R[0,2],-1,1))-np.pi/2;c=np.arctan2(R[0,1],R[0,0])
 return np.array([np.rad2deg(a),-np.rad2deg(b),-np.rad2deg(c),-t[0],t[1]*np.cos(a)-t[2]*np.sin(a),R[:,2]@t])
def apply(P,v):return v@P[:3,:3].T+P[:3,3]
def matrix(P):
 m=vtk.vtkMatrix4x4()
 for i in range(4):
  for j in range(4):m.SetElement(i,j,P[i,j])
 return m
assert np.max(np.abs(F@inverse(r16['model_frame']['reference_kinematics_deg_mm'])@Ti-I))<1e-9
def read(e):
 p=root/pathlib.Path(e['archive_entry']).name
 assert sha(p)==e['sha256'],p
 r=vtk.vtkSTLReader();r.SetFileName(str(p));r.MergingOn();r.Update()
 s=vtk.vtkPolyData();s.DeepCopy(r.GetOutput());assert s.GetNumberOfCells()>0
 return s
def points(s):return vtk_to_numpy(s.GetPoints().GetData()).astype(float)
def collider(a,b):
 c=vtk.vtkCollisionDetectionFilter();c.SetInputData(0,a);c.SetInputData(1,b)
 c.SetMatrix(0,matrix(I));c.SetMatrix(1,matrix(I))
 c.SetBoxTolerance(0);c.SetCellTolerance(0);c.SetCollisionModeToAllContacts()
 return c
def crossings(c,P):
 c.SetMatrix(1,matrix(P));c.Update();return int(c.GetNumberOfContacts())
def cube():
 c=vtk.vtkCubeSource();c.SetXLength(1);c.SetYLength(1);c.SetZLength(1)
 f=vtk.vtkTriangleFilter();f.SetInputConnection(c.GetOutputPort());f.Update()
 s=vtk.vtkPolyData();s.DeepCopy(f.GetOutput());return s
# Direct matrix collision implementation sanity check, including resetting matrix.
test=collider(cube(),cube());p=I.copy();p[0,3]=2
assert crossings(test,p)==0
p[0,3]=.7;assert crossings(test,p)>0
p[0,3]=2;assert crossings(test,p)==0
keys=['Femur','Tibia','Femur_Cartilage','Tibia_cartilage_med','Tibial_cartilage_lat']
meshes={}
for e in manifest['geometry']:
 k=pathlib.Path(e['archive_entry']).stem.removeprefix('S192803_L_knee_').removesuffix('_smooth')
 if k in keys:meshes[k]=read(e)
assert set(meshes)==set(keys)
pairs=[('Femur','Tibia'),('Femur_Cartilage','Tibia_cartilage_med'),('Femur_Cartilage','Tibial_cartilage_lat'),
       ('Femur','Tibia_cartilage_med'),('Femur','Tibial_cartilage_lat'),('Femur_Cartilage','Tibia')]
colliders={(a,b):collider(meshes[a],meshes[b]) for a,b in pairs}
loc={};samples={}
for k,s in meshes.items():
 l=vtk.vtkStaticCellLocator();l.SetDataSet(s);l.BuildLocator();loc[k]=l
 v=points(s)
 # Joint-adjacent portion of bone, chosen by local SI coordinate, not whole shaft.
 # All cartilage vertices eligible.
 if k in ('Femur','Tibia'):
  z=apply(Fi if k=='Femur' else Ti,v)[:,2]
  v=v[np.abs(z)<=65]
 rng=np.random.default_rng(1701)
 samples[k]=v[rng.choice(len(v),min(1500,len(v)),replace=False)]
def nearest(v,l):
 q=[0.,0.,0.];cell=vtk.reference(0);sub=vtk.reference(0);dis=vtk.reference(0.)
 d=[]
 for x in v:
  l.FindClosestPoint(x,q,cell,sub,dis);d.append(np.sqrt(float(dis)))
 d=np.array(d)
 return dict(n=len(d),min_mm=float(d.min()),p05_mm=float(np.quantile(d,.05)),median_mm=float(np.median(d)),within_1mm_fraction=float(np.mean(d<=1)),within_2mm_fraction=float(np.mean(d<=2)))
def audit(P,distances=True):
 Pi=np.linalg.inv(P);rr={}
 for a,b in pairs:
  d={'crossing_pairs':crossings(colliders[a,b],P)}
  if distances:
   d['fixed_to_moving']=nearest(apply(Pi,samples[a]),loc[b])
   d['moving_to_fixed']=nearest(apply(P,samples[b]),loc[a])
  rr[a+'--'+b]=d
 return rr
baseline=audit(I)
assert [baseline[a+'--'+b]['crossing_pairs'] for a,b in pairs[:3]]==[0,174,0],baseline
print('reference',[(k,v['crossing_pairs']) for k,v in baseline.items()],flush=True)
# Same rigid motion of tibia + both cartilage meshes cannot change relative interface.
attached=collider(meshes['Tibia'],meshes['Tibia_cartilage_med'])
at0=crossings(attached,I);assert at0==1227
testP=F@inverse([55.,-5.,-9.,0.,8.,-17.])@Ti
attached.SetMatrix(0,matrix(testP));attached.SetMatrix(1,matrix(testP));attached.Update()
at1=int(attached.GetNumberOfContacts())
# VTK can differ at coplanar triangles after transforms; report rather than hiding.
# Check exact rigid preservation via sampled pairwise distances/point reconstruction.
v=samples['Tibia'][:25];w=apply(testP,v)
rigiderr=float(np.max(np.abs(np.linalg.norm(v[1:]-v[:-1],axis=1)-np.linalg.norm(w[1:]-w[:-1],axis=1))))
assert rigiderr<1e-9
trial=[]
for e in manifest['filtered_motion']:
 p=root/pathlib.Path(e['archive_entry']).name;assert sha(p)==e['sha256']
 w=load_workbook(p,read_only=True,data_only=True);it=w.active.values;h=list(next(it))
 cs=[h.index(x) for x in ['Time(s)','TF F(+)E','TF VrVl(+)','TF IE(+)','TF ML(+)','TF A(+)P','TF S(+)I']]
 data=np.array([[r[i] for i in cs] for r in it],float);w.close()
 assert np.isfinite(data).all() and np.all(np.diff(data[:,0])>0)
 # 21 equally spaced row indices + minimum and maximum flexion records (dedup).
 idx=sorted(set(np.linspace(0,len(data)-1,21).round().astype(int).tolist()+[int(np.argmin(data[:,1])),int(np.argmax(data[:,1]))]))
 records=[]
 for i in idx:
  time,k=data[i,0],data[i,1:]
  pose=F@inverse(k)@Ti
  assert np.max(np.abs(forward(Fi@pose@T)-k))<1e-9
  row=dict(row_index=i,time_s=float(time),tf_deg_mm=k.tolist(),tibia_native_to_femur_fixed_world=pose.tolist(),pairs=audit(pose))
  records.append(row)
  print(p.name,i,round(k[0],1),[v['crossing_pairs'] for v in row['pairs'].values()],flush=True)
 # Synthetic ±1 mm position sensitivity at min/max flexion, along femoral local SI.
 sens=[]
 for i in (int(np.argmin(data[:,1])),int(np.argmax(data[:,1]))):
  p0=F@inverse(data[i,1:])@Ti
  for shift in [-1.,0.,1.]:
   pose=p0.copy();pose[:3,3]+=shift*F[:3,2]
   sens.append(dict(row_index=i,flexion_deg=float(data[i,1]),shift_mm=shift,pairs=audit(pose,False)))
 trial.append(dict(file=p.name,sha256=e['sha256'],total_measurement_rows=len(data),sampled_rows=len(records),records=records,sensitivity=sens))
summary={}
for a,b in pairs:
 k=a+'--'+b
 vals=[r['pairs'][k]['crossing_pairs'] for t in trial for r in t['records']]
 summary[k]=dict(poses_with_crossings=sum(x>0 for x in vals),sampled_poses=len(vals),min_crossing_pairs=min(vals),max_crossing_pairs=max(vals))
report=dict(specimen='S192803',source='https://zenodo.org/records/10521352',source_model='https://zenodo.org/records/10416664',benchmark016_sha256=sha(j16),source_manifest=manifest,pose_definition='D = F @ P @ inverse(T); femur fixed; tibia and its two cartilage surfaces move rigidly together',sample_rule='21 evenly spaced row indices plus extrema of recorded flexion per trial; no interpolation',reference_pose=baseline,rigid_controls={'tibia_medial_cartilage_crossings_identity':at0,'same_rigid_transform_both':at1,'sampled_pair_distance_preservation_mm':rigiderr},trials=trial,summary=summary,limitations='Geometry-only candidate poses using source model frames and measured kinematics. Sampled unsigned point-to-triangle distances and triangle crossing counts neither measure contact pressure nor penetration volume nor injury. No deformation, no meniscus, patella, ligaments, muscle or force. Passive cadaver data, not gym exercises. Correspondence and CT registration imperfect; ±1 mm sensitivity is not confidence interval.')
out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
print(json.dumps(summary,indent=2),flush=True)
