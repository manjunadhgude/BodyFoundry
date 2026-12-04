"""V20 joint-coordinate proxy diagnostics against published squat observations.
No clinical validation, no exercise prescription or motion export.
python benchmark_012.py V20_SOURCE_ZIP RIG_RUNTIME OUTPUT_JSON
"""
import sys,pathlib,zipfile,json,base64,tempfile,shutil,subprocess,hashlib
import numpy as np
from scipy.spatial.transform import Rotation
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
source,runtime,out=map(pathlib.Path,sys.argv[1:]);runtime=runtime.resolve()
shutil.copyfile(pathlib.Path(__file__).with_suffix('.mjs'),runtime/'benchmark_012.mjs')
with zipfile.ZipFile(source) as z:data=z.read('assets/anatomy-data.js')
s=data.decode();items={x['name']:x for x in json.loads(s[s.index('=[')+1:s.rindex(';')])}
with tempfile.TemporaryDirectory() as td:
    td=pathlib.Path(td);(td/'data.js').write_bytes(data)
    subprocess.run(['node',str(runtime/'benchmark_012.mjs'),str(td/'data.js'),str(td/'rig.json')],check=True,cwd=runtime)
    rig=json.loads((td/'rig.json').read_text())
idx={x['name']:x['idx'] for x in rig['items']}
def unit(v):return v/np.linalg.norm(v)
def proj(v,n):return unit(v-n*np.dot(v,n))
def deg(x):return float(np.degrees(x))
def angle(u,v):return deg(np.arccos(np.clip(np.dot(u,v),-1,1)))
def signed(u,v,n):return deg(np.arctan2(np.dot(np.cross(u,v),n),np.dot(u,v)))
def get(pose,side):
    w={k:np.asarray(v) for k,v in pose['world'].items()};q=pose['q']
    hip,knee,ankle=[w[side+k] for k in ('thigh','shin','foot')]
    f=Rotation.from_quat(q[side+'thigh']);t=Rotation.from_quat(q[side+'shin'])
    return hip,knee,ankle,f,t
def measures(pose,side):
    hip,knee,ankle,f,t=get(pose,side);faxis=unit(hip-knee);taxis=unit(knee-ankle)
    # Rig has no measured epicondylar or mechanical axes. Project atlas +/-X as transverse proxy.
    # Signed about each tibial proxy axis; mirrored legs have opposite signs, not a clinical convention.
    ref=np.array([1.,0,0]);fa=f.apply(ref);ta=t.apply(ref)
    axial=signed(proj(ta,taxis),proj(fa,taxis),taxis)
    return angle(faxis,taxis),axial
def poly(v,f):
    p=vtk.vtkPoints();p.SetData(numpy_to_vtk(v,deep=True));c=vtk.vtkCellArray()
    c.SetCells(len(f),numpy_to_vtkIdTypeArray(np.column_stack([np.full(len(f),3,dtype=np.int64),f]).ravel(),deep=True))
    q=vtk.vtkPolyData();q.SetPoints(p);q.SetPolys(c);return q
def mesh(p,n):
    x=items[n];v=np.frombuffer(base64.b64decode(x['v']),dtype='<f4').reshape(-1,3).astype(float)
    faces=np.frombuffer(base64.b64decode(x['i']),dtype='<u4').reshape(-1,3).astype(np.int64)
    m=np.array(p['matrices']).reshape(-1,4,4).transpose(0,2,1)[idx[n]]
    return v@m[:3,:3].T+m[:3,3],faces
def contacts(a,b):
    col=vtk.vtkCollisionDetectionFilter();col.SetInputData(0,a);col.SetInputData(1,b)
    m=vtk.vtkMatrix4x4();m.Identity();n=vtk.vtkMatrix4x4();n.Identity()
    col.SetMatrix(0,m);col.SetMatrix(1,n);col.SetBoxTolerance(0);col.SetCellTolerance(0);col.SetCollisionModeToAllContacts();col.Update()
    return int(col.GetNumberOfContacts())
def unwrap(a):return np.degrees(np.unwrap(np.radians(a)))
results={}
for side in ['L','R']:
    poses=rig['poses'];phases=np.array([p['phase'] for p in poses]);vals=np.array([measures(p,side) for p in poses]);vals[:,1]=unwrap(vals[:,1])
    # Same exact authored pose at p and 1-p; compare all sampled poses using matrices and anchors.
    diffs=[np.max(np.abs(np.array(poses[i]['matrices'])-np.array(poses[-1-i]['matrices']))) for i in range(101)]
    # Interpolate the rig proxy by segment angle, not time; no extrapolation.
    desc=vals[:101];asc=vals[100:][::-1]
    order=np.argsort(desc[:,0]);order2=np.argsort(asc[:,0])
    target=[a for a in [0,10,20,30,40,50,60,70,80,90] if max(desc[:,0].min(),asc[:,0].min())<=a<=min(desc[:,0].max(),asc[:,0].max())]
    comparison=[dict(angle_deg=a,descent_proxy_deg=float(np.interp(a,desc[order,0],desc[order,1])),ascent_proxy_deg=float(np.interp(a,asc[order2,0],asc[order2,1]))) for a in target]
    # Axial rotation perturbation around actual rigid shin line, preserving both original anchors.
    # Magnitude from published 0–50° change, NOT a prescription or registered transfer.
    ps=poses[int(np.argmin(abs(desc[:,0]-50)))];hip,knee,ankle,f,t=get(ps,side);axis=unit(knee-ankle)
    sf=side.lower();fv,ff=mesh(ps,'Femur.'+sf);tv,tf=mesh(ps,'Tibia.'+sf);pv,pf=mesh(ps,'Patella.'+sf)
    fem=poly(fv,ff);sweep=[]
    for turn in sorted(set([-19.2,-13.7,-8.2,-5.,0.,5.,8.2,13.7,19.2])):
        rot=Rotation.from_rotvec(axis*np.radians(turn))
        move=lambda v:rot.apply(v-knee)+knee
        err=max(np.linalg.norm(move(knee)-knee),np.linalg.norm(move(ankle)-ankle))*1000
        assert err<1e-7
        tib=poly(move(tv),tf);pat=poly(move(pv),pf)
        sweep.append(dict(axial_perturbation_deg=turn,anchor_error_mm=float(err),femur_tibia_crossings=contacts(fem,tib),femur_patella_crossings=contacts(fem,pat),tibia_patella_crossings=contacts(tib,pat)))
    results[side]=dict(flexion_proxy_range_deg=[float(min(vals[:,0])),float(max(vals[:,0]))],axial_proxy_range_deg=[float(min(vals[:,1])),float(max(vals[:,1]))],max_paired_matrix_difference=float(max(diffs)),paired_angles=comparison,max_ascent_descent_axial_proxy_difference_deg=max(abs(r['descent_proxy_deg']-r['ascent_proxy_deg']) for r in comparison),perturbation_phase=ps['phase'],perturbation_flexion_proxy_deg=measures(ps,side)[0],perturbation=sweep,curve=[dict(phase=float(phases[i]),flexion_proxy_deg=float(x[0]),axial_proxy_deg=float(x[1])) for i,x in enumerate(vals)])
    print(side,results[side]['flexion_proxy_range_deg'],results[side]['axial_proxy_range_deg'],comparison,ps['phase'],sweep,flush=True)
out.write_text(json.dumps(dict(mesh_sha256=hashlib.sha256(data).hexdigest(),source='Kono et al. 2024 doi:10.1016/j.asmart.2024.01.003; published aggregate, no individual data',published_femoral_external_rotation_change_0_to_50_deg={'mean':13.7,'sd':5.5},published_direction_dependence={'rotation':'10–40 degrees','medial_AP':'10–60 degrees'},limitations='Axes are unregistered rig proxies; not directly interchangeable with clinical joint coordinates; no subject-specific geometry or loads; perturbations in both directions are diagnostic, not physiological transfer; no independent expert review',results=results),indent=2,allow_nan=False)+'\n')
