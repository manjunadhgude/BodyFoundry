"""S192803 source-model frame recovery and independent surface consistency check.
Usage: python benchmark_016.py KNEE015 KNEE016 OUTPUT_JSON
No tissue force, injury, or exercise prediction.
"""
import pathlib,sys,json,hashlib,zipfile
import numpy as np
import vtk
from vtk.util.numpy_support import vtk_to_numpy
from scipy.spatial.transform import Rotation
from openpyxl import load_workbook
src,root,out=map(pathlib.Path,sys.argv[1:])
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def stl(p):
 r=vtk.vtkSTLReader();r.SetFileName(str(p));r.Update()
 s=vtk.vtkPolyData();s.DeepCopy(r.GetOutput());return s
def abaqus(p):
 nodes={};tri=[];mode=''
 for line in p.read_text().splitlines():
  line=line.strip()
  if line.startswith('**') or not line:continue
  if line.startswith('*'):
   mode='n' if line.upper().startswith('*NODE') else 'e' if line.upper().startswith('*ELEMENT,TYPE=R3D3') else '';continue
  if mode=='n':
   z=line.split(',');nodes[int(z[0])]=[float(v) for v in z[1:4]]
  if mode=='e':
   z=line.split(',');tri.append([int(v) for v in z[1:4]])
 assert len(tri)>0
 ids=list(nodes);idx={n:i for i,n in enumerate(ids)}
 pts=vtk.vtkPoints();pts.SetDataTypeToDouble()
 for n in ids:pts.InsertNextPoint(nodes[n])
 cells=vtk.vtkCellArray()
 for face in tri:
  cells.InsertNextCell(3)
  for n in face:cells.InsertCellPoint(idx[n])
 s=vtk.vtkPolyData();s.SetPoints(pts);s.SetPolys(cells);return s
def frame(n,base):
 o,x,y,z=[np.array(n[base+i]) for i in range(1,5)]
 x=(x-o)/np.linalg.norm(x-o);z0=(z-o)/np.linalg.norm(z-o)
 z=np.cross(x,y-o);z/=np.linalg.norm(z);y=np.cross(z,x)
 T=np.eye(4);T[:3,:3]=np.column_stack((x,y,z));T[:3,3]=o
 assert np.allclose(T[:3,:3].T@T[:3,:3],np.eye(3),atol=1e-10)
 assert np.linalg.det(T[:3,:3])>0
 return T,float(np.rad2deg(np.arccos(np.clip(z0@z,-1,1))))
def transform(s,T):
 M=vtk.vtkMatrix4x4()
 for i in range(4):
  for j in range(4):M.SetElement(i,j,T[i,j])
 t=vtk.vtkTransform();t.SetMatrix(M);f=vtk.vtkTransformPolyDataFilter();f.SetInputData(s);f.SetTransform(t);f.Update()
 r=vtk.vtkPolyData();r.DeepCopy(f.GetOutput());return r
def distance(a,b,mask=None,n=6000):
 v=vtk_to_numpy(a.GetPoints().GetData()).astype(float)
 if mask is not None:v=v[mask(v)]
 rng=np.random.default_rng(1601);v=v[rng.choice(len(v),min(n,len(v)),replace=False)]
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(b);loc.BuildLocator()
 q=[0.,0.,0.];cell=vtk.reference(0);sub=vtk.reference(0);dsq=vtk.reference(0.);ds=[]
 for x in v:
  loc.FindClosestPoint(x,q,cell,sub,dsq);ds.append(np.sqrt(float(dsq)))
 d=np.asarray(ds)
 return dict(samples=len(d),median_mm=float(np.median(d)),p95_mm=float(np.quantile(d,.95)),max_mm=float(d.max()),fraction_within_2mm=float(np.mean(d<=2)))
def forward(T):
 # Source authors' GET_GSKIN_OUTPUT.py convention, stable atan2 version on observed angular domain.
 R,t=T[:3,:3],T[:3,3]
 a=np.arctan2(R[1,2],R[2,2]);b=np.arccos(np.clip(R[0,2],-1,1))-np.pi/2;c=np.arctan2(R[0,1],R[0,0])
 return np.array([np.rad2deg(a),-np.rad2deg(b),-np.rad2deg(c),-t[0],t[1]*np.cos(a)-t[2]*np.sin(a),R[:,2]@t])
def inverse(k):
 a,b,c=np.deg2rad(k[:3]);b,c=-b,-c
 R=Rotation.from_rotvec([-a,0,0]).as_matrix()@Rotation.from_rotvec([0,-b,0]).as_matrix()@Rotation.from_rotvec([0,0,-c]).as_matrix()
 A=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],R[:,2]])
 t=np.linalg.solve(A,[-k[3],k[4],k[5]])
 T=np.eye(4);T[:3,:3]=R;T[:3,3]=t;return T
nodes={}
for line in (root/'GS_KIN_AXES.inp').read_text().splitlines():
 s=line.strip().split(',')
 if len(s)==4 and s[0].strip().isdigit():
  n=int(s[0])
  if n in [base+i for base in (1980000,1280000) for i in range(1,5)]:nodes[n]=[float(x) for x in s[1:]]
assert len(nodes)==8
F,fe=frame(nodes,1980000);T,te=frame(nodes,1280000)
ref=np.linalg.inv(F)@T;refk=forward(ref);assert np.allclose(inverse(refk),ref,atol=1e-10)
# No fitting: verify source model and raw MRI surfaces in original published world frame, and aligned CT surfaces
# in the source-model local clinical frame. Raw MRI is cropped, so use it only as query.
geometry={}
for bone,model,ct,M in [('Femur','BONE1-FEMUR-S192803L.inp','Femur',F),('Tibia','BONE2-TIBFIB-S192803L.inp','TibFib',T)]:
 mri=stl(src/('S192803_L_knee_'+bone+'_smooth.stl'));inp=abaqus(root/model);aligned=stl(root/('S192803_'+ct+'_Left_aligned.stl'));local=transform(inp,np.linalg.inv(M))
 geom=dict(mri_bounds_mm=list(mri.GetBounds()),model_bounds_mm=list(inp.GetBounds()),aligned_ct_bounds_mm=list(aligned.GetBounds()),model_local_bounds_mm=list(local.GetBounds()),raw_mri_to_source_model=distance(mri,inp),raw_mri_overlap_to_source_model=distance(mri,inp,lambda v:(v[:,2]>inp.GetBounds()[4]+5)&(v[:,2]<inp.GetBounds()[5]-5)),source_model_to_raw_mri=distance(inp,mri),model_local_to_aligned_ct=distance(local,aligned),mri_local_to_aligned_ct=distance(transform(mri,np.linalg.inv(M)),aligned),model_triangles=inp.GetNumberOfCells())
 geometry[bone]=geom;print(bone,geom,flush=True)
motion=[]
for p in sorted(src.glob('*PFLEX*filtered.xlsx')):
 w=load_workbook(p,read_only=True,data_only=True);rows=w.active.values;h=list(next(rows));keys=['TF F(+)E','TF VrVl(+)','TF IE(+)','TF ML(+)','TF A(+)P','TF S(+)I'];cols=[h.index(x) for x in keys]
 err=[];det=[];angles=[]
 for r in rows:
  k=np.array([r[i] for i in cols],float);P=inverse(k);err.append(np.abs(forward(P)-k));det.append(abs(np.linalg.det(P[:3,:3])-1));angles.append(k[0])
 w.close()
 row=dict(file=p.name,rows=len(err),max_roundtrip_abs_error=np.max(err,axis=0).tolist(),max_rotation_determinant_error=max(det),flexion_range_deg=[min(angles),max(angles)])
 motion.append(row);print(row,flush=True)
assert sum(x['rows'] for x in motion)==19000
assert max(max(x['max_roundtrip_abs_error']) for x in motion)<1e-9
report=dict(specimen='S192803',source_geometry='https://zenodo.org/records/10521352',source_model='https://zenodo.org/records/10416664',source_frame_sha256=sha(root/'GS_KIN_AXES.inp'),processing_archive_sha256=sha(root/'processing.zip'),source_input_hashes={p.name:sha(p) for p in sorted(root.glob('*.inp'))},aligned_ct_manifest=json.loads((root/'manifest.json').read_text()),model_frame={'femur_local_to_model':F.tolist(),'tibia_local_to_model':T.tolist(),'source_z_axis_discrepancy_deg':[fe,te],'tibia_to_femur_reference':ref.tolist(),'reference_kinematics_deg_mm':refk.tolist()},geometry=geometry,motion=motion,limits='Source-model reference frames recovered; raw-scan/model and aligned CT consistency assessed geometrically without fitting, not independently validated. Round trip only checks convention algebra; does not validate observed poses, forces, tissue deformation, patellar motion, or clinical safety.')
out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
