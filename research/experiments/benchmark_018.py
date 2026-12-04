"""Audit S192803 MRI-KLA passive-flexion finite-element exports and matched-pose rigid replay.
Usage: python benchmark_018.py KNEE015 KNEE016 BENCH016_JSON OUT_JSON
Published solver outputs, not independent measurements. No tissue solver or clinical prediction.
"""
import sys,pathlib,json,zipfile,hashlib,csv,io,collections
import numpy as np
from scipy.io import loadmat
import vtk

root,model,j16,out=map(pathlib.Path,sys.argv[1:])
manifest=json.loads((root/'manifest.json').read_text());r16=json.loads(j16.read_text())
assert manifest['specimen']==r16['specimen']=='S192803'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
zpath=root/'zenodo-results.zip';proc=model/'processing.zip'
assert hashlib.md5(zpath.read_bytes()).hexdigest()=='7dcbdce277657e0e8190778ae46aba32'
assert hashlib.md5(proc.read_bytes()).hexdigest()=='beec496b25f0d8f9b622a2381ae2b4e9'
z=zipfile.ZipFile(zpath);pzip=zipfile.ZipFile(proc)
base='Results/MRI-KLA/'
entries={}
def read(n):
 b=z.read(base+n);entries[base+n]=hashlib.sha256(b).hexdigest();return b
def mat(n):return loadmat(io.BytesIO(read('MAT/PFLEX.odb_'+n+'.mat')),simplify_cells=True)
def table(n):
 s=read('CSV/PFLEX.odb'+n+'.csv').decode()
 rows=list(csv.reader(io.StringIO(s)));h=[c.strip() for c in rows[0]]
 data=np.array([[float(x) for x in row if x.strip()] for row in rows[1:] if row],float)
 assert data.shape==(51,len(h)) and np.isfinite(data).all()
 return h,data
D=mat('GSDynamics');L=mat('LigForce');C=mat('ContactPressureMap');A=mat('ContactArea');Q=mat('COP')
time=D['Times'];assert len(time)==51 and np.all(np.diff(time)>0)
g=D['gskin'];loads=D['Loads'];assert g.shape==loads.shape==(51,6)
def err(a,b):return float(np.max(np.abs(a-b)))
def range2(a):return [float(np.min(a)),float(np.max(a))]
def exacttime(a):return err(a,time)
times={'gskin_force':exacttime(D['Times_Force']),'ligament_motion':exacttime(L['Times']),'ligament_force':exacttime(L['Times_Force']),'pressure':exacttime(C['Times']),'area_lateral':exacttime(A['CAREA_LAT'][:,0]),'area_medial':exacttime(A['CAREA_MED'][:,0]),'COP_global':exacttime(Q['COPGCS'][:,0]),'COP_tibial':exacttime(Q['COPTCS'][:,0]),'force_global':exacttime(Q['Force_Vector_GCS'][:,0]),'force_tibial':exacttime(Q['Force_Vector_TCS'][:,0])}
assert max(times.values())<1e-6
assert np.all(C['Valid_Frames']==1)
P=np.moveaxis(D['TCS_to_FCS_TransMat'],-1,0)
FG=np.moveaxis(D['GCS_to_FCS_TransMat'],-1,0)
TG=np.moveaxis(D['GCS_to_TCS_TransMat'],-1,0)
chain=err(P,FG@np.linalg.inv(TG))
rot=P[:,:3,:3];tr=P[:,:3,3]
alpha=np.arctan2(rot[:,1,2],rot[:,2,2]);beta=np.arccos(np.clip(rot[:,0,2],-1,1))-np.pi/2;gamma=np.arctan2(rot[:,0,1],rot[:,0,0])
k_recon=np.column_stack((np.rad2deg(alpha),-np.rad2deg(beta),-np.rad2deg(gamma),-tr[:,0],tr[:,1]*np.cos(alpha)-tr[:,2]*np.sin(alpha),(rot[:,:,2]*tr).sum(1)))
assert chain<1e-9 and err(k_recon,g)<1e-9
orthog=err(rot@rot.transpose(0,2,1),np.eye(3));assert orthog<1e-9
assert np.allclose(np.linalg.det(rot),1,atol=1e-9)
# Cross-check CSV against corresponding MAT data at serialized numerical precision.
hd,dc=table('_GSDynamics');hl,lc=table('_LigForceCombined');hi,ic=table('_LigForceIndividual')
ha,ac=table('CAREA');hf,fc=table('_ContactLoad')
csv_checks={
 'dynamics':err(dc,np.column_stack((time,g,loads))),
 'ligament_combined':err(lc,np.column_stack((time,g,L['Ligament_Loads_Combined']))),
 'ligament_individual':err(ic,np.column_stack((time,g,L['Ligament_Loads_Individual']))),
 'area':err(ac,np.column_stack((time,A['CAREA_LAT'][:,1],A['CAREA_MED'][:,1]))),
 'contact_load':err(fc,np.column_stack((Q['COPGCS'],Q['Force_Vector_GCS'][:,1:])))}
assert max(csv_checks.values())<1e-6
assert err(L['gskin'],g)<1e-9
for field in ('TCS_to_FCS_TransMat','GCS_to_TCS_TransMat','GCS_to_FCS_TransMat'):assert err(L[field],D[field])<1e-9
assert err(Q['GCS_to_TCS_TransMat'],D['GCS_to_TCS_TransMat'])<1e-9
# Confirm original exports collect normal contact force and connector total force/moment.
cpcode=pzip.read('Processing Code/MRI-KLA/GET_CONTACT_OUTPUT_surf.py').decode()
ligcode=pzip.read('Processing Code/MRI-KLA/GET_ELEMS_CTF1_Full.py').decode()
assert "CPRESS" in cpcode and "CFN1_LAT" in cpcode and 'CFN1_LAT (mm)' in cpcode
assert 'bundle_name=np.unique(bundle_name)' in ligcode and 'ligament_forces[:,elem-1]+=force_values[:,counter]' in ligcode
forcecode=pzip.read('Processing Code/MRI-KLA/GET_FORCE_DISPLACEMENT.py').decode()
assert '["CTM1","CTF1"]' in forcecode
# Correct bundle columns by numeric group ID, not alphabetical export header.
lab=L['Ligament_Labels'];ids=np.array([int(x) for x in lab['Bundle_Group_Number']]);names=np.char.strip(lab['Bundle'])
fibre=np.char.strip(lab['Ligament_Name']);elem=np.array([int(x) for x in lab['Element_Number']])
assert len(set(elem))==31 and len(fibre)==31 and list(fibre)==hi[7:]
bundle=[];sums=[];group_members={}
for i in range(1,15):
 n=np.unique(names[ids==i]);assert len(n)==1
 b=str(n[0]);bundle.append(b);sums.append(L['Ligament_Loads_Individual'][:,ids==i].sum(1))
 group_members[b]=elem[ids==i].tolist()
combined=L['Ligament_Loads_Combined'];sumerr=err(np.column_stack(sums),combined);assert sumerr<1e-9
mismatch=[dict(column=i+1,csv_header=a,verified_numeric_group=b) for i,(a,b) in enumerate(zip(hl[7:],bundle)) if a!=b]
duplicate=[dict(label=k,element_ids=elem[fibre==k].tolist()) for k,v in collections.Counter(fibre).items() if v>1]
lig_stats={}
for i,b in enumerate(bundle):
 v=combined[:,i];j=int(np.argmax(v))
 lig_stats[b]=dict(element_ids=group_members[b],signed_connector_force_range_N=range2(v),peak_positive_frame=j,peak_positive_flexion_deg=float(g[j,0]),negative_frames=int(np.sum(v<0)))
# Validate vector and point transforms across exported coordinate systems.
R=TG[:,:3,:3];t=TG[:,:3,3]
coord_errors={}
for s,sl in [('LAT',slice(1,4)),('MED',slice(4,7))]:
 v=Q['Force_Vector_GCS'][:,sl];p=Q['COPGCS'][:,sl]
 coord_errors[s]=dict(force_vector_N=err(np.einsum('nij,nj->ni',R,v),Q['Force_Vector_TCS'][:,sl]),cop_position_mm=err(np.einsum('nij,nj->ni',R,p)+t,Q['COPTCS'][:,sl]))
assert max(v for q in coord_errors.values() for v in q.values())<1e-8
pressure={};comp={};frames=[]
for side,sl in [('LAT',slice(1,4)),('MED',slice(4,7))]:
 v=C[side+'_CP'];n=C[side+'_Node_Numbers'];a=A['CAREA_'+side][:,1];f=Q['Force_Vector_GCS'][:,sl];mag=np.linalg.norm(f,axis=1)
 assert v.shape==(51,len(n)) and len(np.unique(n))==len(n) and np.isfinite(v).all() and np.all(a>=0)
 peak=np.unravel_index(v.argmax(),v.shape)
 pressure[side]=dict(nodes=len(n),entries=v.size,min_raw=float(v.min()),max_raw=float(v.max()),positive_values=int(np.sum(v>0)),negative_values=int(np.sum(v<0)),zero_values=int(np.sum(v==0)),frames_with_negative_values=int(np.sum(np.any(v<0,axis=1))),positive_only_global_p99_raw=float(np.quantile(v[v>0],.99)),peak_frame=int(peak[0]),peak_node_id=int(n[peak[1]]),peak_flexion_deg=float(g[peak[0],0]),zero_area_positive_pressure_frames=int(np.sum((a==0)&(v.max(1)>0))))
 comp[side]=dict(contact_area_mm2_range=range2(a),resultant_normal_contact_force_N_range=range2(mag),force_magnitude_over_area_N_per_mm2_range=range2(mag[a>0]/a[a>0]),zero_area_frames=int(np.sum(a==0)))
# Exact source FE pose relative transforms replayed with undeformed MRI anatomy; no angle matching to other experiments.
F=np.array(r16['model_frame']['femur_local_to_model']);T=np.array(r16['model_frame']['tibia_local_to_model']);Ti=np.linalg.inv(T)
meshes={};keys=['Femur','Tibia','Femur_Cartilage','Tibia_cartilage_med','Tibial_cartilage_lat']
for e in manifest['geometry']:
 name=pathlib.Path(e['archive_entry']).stem.removeprefix('S192803_L_knee_').removesuffix('_smooth')
 if name not in keys:continue
 p=root/pathlib.Path(e['archive_entry']).name;assert sha(p)==e['sha256']
 r=vtk.vtkSTLReader();r.SetFileName(str(p));r.Update();s=vtk.vtkPolyData();s.DeepCopy(r.GetOutput());meshes[name]=s
assert set(meshes)==set(keys)
def vtkmat(P):
 m=vtk.vtkMatrix4x4()
 for i in range(4):
  for j in range(4):m.SetElement(i,j,P[i,j])
 return m
pairs={'bones':('Femur','Tibia'),'MED':('Femur_Cartilage','Tibia_cartilage_med'),'LAT':('Femur_Cartilage','Tibial_cartilage_lat')}
cc={}
for k,(a,b) in pairs.items():
 c=vtk.vtkCollisionDetectionFilter();c.SetInputData(0,meshes[a]);c.SetInputData(1,meshes[b]);c.SetMatrix(0,vtkmat(np.eye(4)));c.SetBoxTolerance(0);c.SetCellTolerance(0);c.SetCollisionModeToAllContacts();cc[k]=c
def crosses(P):
 d={}
 for k,c in cc.items():
  c.SetMatrix(1,vtkmat(P));c.Update();d[k]=int(c.GetNumberOfContacts())
 return d
assert crosses(np.eye(4))=={'bones':0,'MED':174,'LAT':0}
for i in range(51):
 cross=crosses(F@P[i]@Ti)
 f=dict(frame=i,time_s=float(time[i]),gskin_deg_mm=g[i].tolist(),connector_loads_Nmm_N=loads[i].tolist(),corrected_bundle_forces_N=combined[i].tolist(),rigid_crossings=cross)
 for side,sl in [('LAT',slice(1,4)),('MED',slice(4,7))]:
  v=C[side+'_CP'][i];a=float(A['CAREA_'+side][i,1]);force=float(np.linalg.norm(Q['Force_Vector_GCS'][i,sl]))
  f[side]=dict(area_mm2=a,normal_contact_force_magnitude_N=force,force_magnitude_div_area_N_per_mm2=(force/a if a>0 else None),raw_pressure_min=float(v.min()),raw_pressure_max=float(v.max()),positive_nodes=int(np.sum(v>0)),negative_nodes=int(np.sum(v<0)))
 frames.append(f)
 print(i,round(g[i,0],2),cross,flush=True)
compare={}
for side in ('LAT','MED'):
 x=np.array([f['rigid_crossings'][side] for f in frames]);y=A['CAREA_'+side][:,1]
 compare[side]=dict(rigid_crossing_frames=int(np.sum(x>0)),fe_positive_area_frames=int(np.sum(y>0)),fe_area_positive_rigid_crossing_zero=int(np.sum((y>0)&(x==0))),fe_area_zero_rigid_crossing_positive=int(np.sum((y==0)&(x>0))),rigid_crossing_range=range2(x),pearson_crossings_vs_FE_area=(float(np.corrcoef(x,y)[0,1]) if np.std(x)>0 and np.std(y)>0 else None))
report=dict(specimen='S192803',source_model='https://zenodo.org/records/10416664',source_results='https://zenodo.org/records/10521352',results_archive_sha256=sha(zpath),processing_archive_sha256=sha(proc),source_entry_sha256=entries,benchmark016_sha256=sha(j16),frames=51,frame_time_s_range=range2(time),flexion_deg_range=range2(g[:,0]),time_alignment_max_abs_s=times,transform_checks={'chain_max_abs':chain,'kinematic_reconstruction_max_abs':err(k_recon,g),'rotation_orthogonality_max_abs':orthog},csv_mat_max_abs=csv_checks,contact_transform_checks=coord_errors,contact_load_header_issue='CSV calls CFN vector components mm; original source reads CFN history output, force in N under model N-mm units. COP positions mm. Loads from CTM1/CTF1 connector histories, not total joint reaction.',ligament_bundle_sum_max_abs_N=sumerr,verified_bundle_order=bundle,bundle_header_mismatches=mismatch,duplicate_fiber_labels=duplicate,ligament_bundle_stats=lig_stats,pressure_map_audit=pressure,contact_compartments=comp,rigid_vs_fe_same_pose=compare,rigid_bone_crossing_frames=sum(f['rigid_crossings']['bones']>0 for f in frames),frame_results=frames,limitations='Solver simulation, not measured pressure or ligament force. Raw CPRESS values preserved, expected N/mm^2 with N-mm units but signs/extremes, spatial node mapping and solver/contact definition require further audit; no pressure heatmap released. Source code uses positional ordering per frame without validating node identity across frames; final node IDs unique but frame-to-frame consistency unproven. Contact force magnitude/area is a proxy, not mean nodal pressure. Connector signed forces are not validated tension or injury. Rigid replay uses raw MRI geometry, not the source FE contact surfaces (019 verifies rigid cartilage with compliant penalty contact), so no quantitative contact validation or clinical prediction.')
out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
print('summary',json.dumps(compare),flush=True)
