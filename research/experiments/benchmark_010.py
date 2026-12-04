"""Actual V20 anatomy mesh audit and experimental dual-quaternion skinning.
Usage: python benchmark_010.py V20_SOURCE_ZIP RIG_RUNTIME OUTPUT_JSON
Research only: no raw meshes or rendered anatomy redistributed.
"""
import sys,pathlib,zipfile,json,base64,tempfile,shutil,subprocess,hashlib
import numpy as np
from scipy.spatial.transform import Rotation
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
source,runtime,out=map(pathlib.Path,sys.argv[1:]);runtime=runtime.resolve()
shutil.copyfile(pathlib.Path(__file__).with_suffix('.mjs'),runtime/'benchmark_010.mjs')
names=['Humerus.l','Radius.l','Ulna.l','Femur.l','Tibia.l','Patella.l','Long head of biceps brachii.l','Short head of biceps brachii.l','Brachialis muscle.l','Long head of triceps brachii.l','Rectus femoris muscle.l','Vastus medialis muscle.l','Vastus lateralis muscle.l','Anterior cruciate ligament.l','Posterior cruciate ligament.l','Medial meniscus.l','Lateral meniscus.l']
names+=['Tendon portion — '+n for n in names[6:13]]
pairs=[('Humerus.l','Radius.l'),('Humerus.l','Ulna.l'),('Femur.l','Tibia.l'),('Femur.l','Patella.l'),('Femur.l','Anterior cruciate ligament.l'),('Tibia.l','Anterior cruciate ligament.l'),('Femur.l','Medial meniscus.l'),('Tibia.l','Medial meniscus.l'),('Femur.l','Lateral meniscus.l'),('Humerus.l','Brachialis muscle.l'),('Humerus.l','Long head of biceps brachii.l'),('Femur.l','Vastus medialis muscle.l')]
with zipfile.ZipFile(source) as z: data=z.read('assets/anatomy-data.js')
s=data.decode();allitems=json.loads(s[s.index('=[')+1:s.rindex(';')]);items={x['name']:x for x in allitems}
def decode(item):
    return np.frombuffer(base64.b64decode(item['v']),dtype='<f4').reshape(-1,3).astype(float),np.frombuffer(base64.b64decode(item['i']),dtype='<u4').reshape(-1,3).astype(np.int64)
def topology(v,f):
    # Exact duplicate vertex coordinates are welded only for topological counting.
    _,idx=np.unique(v,axis=0,return_inverse=True); f=idx[f]
    edges=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]])
    und=np.sort(edges,axis=1);unique,inv,count=np.unique(und,axis=0,return_inverse=True,return_counts=True)
    sign=np.where(edges[:,0]<edges[:,1],1,-1)
    sums=np.bincount(inv,weights=sign,minlength=len(unique))
    return dict(watertight_oriented=bool((count==2).all() and (sums==0).all() and (unique[:,0]!=unique[:,1]).all()),boundary_edges=int((count==1).sum()),nonmanifold_edges=int((count>2).sum()))
def signed_volume(v,f):
    t=v[f];return float(np.sum(np.einsum('ij,ij->i',t[:,0],np.cross(t[:,1],t[:,2])))/6)
def volume(v,f):return abs(signed_volume(v,f))
def weld_map(v):
    _,indices,inv=np.unique(v,axis=0,return_index=True,return_inverse=True)
    return indices,inv
def seam_error(v,indices,inv):
    return float(np.max(np.linalg.norm(v-v[indices][inv],axis=1)))
def volume_correct(v,f,restv,split):
    # Restore signed volume of a welded composite by unconstrained geometric
    # gradient steps on muscle vertices only; tendon and shared seam nodes fixed.
    indices,inv=weld_map(restv);q=v[indices].copy();tri=inv[f]
    fixed=np.zeros(len(q),dtype=bool);fixed[inv[split:]]=True
    target=signed_volume(restv,f);initial=q.copy()
    assert seam_error(v,indices,inv)<1e-7
    for _ in range(30):
        residual=target-signed_volume(q,tri)
        if abs(residual)<=max(1e-13,abs(target)*1e-8):break
        t=q[tri];g=np.zeros_like(q)
        for j in range(3):
            np.add.at(g,tri[:,j],np.cross(t[:,(j+1)%3],t[:,(j+2)%3])/6)
        g[fixed]=0
        den=np.sum(g*g)
        if den<1e-24:break
        step=g*residual/den
        for k in range(15):
            candidate=q+step*2**(-k)
            if abs(target-signed_volume(candidate,tri))<abs(residual):
                q=candidate;break
        else:break
    assert np.array_equal(q[fixed],initial[fixed])
    return q[inv],float(np.max(np.linalg.norm(q-initial,axis=1)))
def stats(x):
    x=np.asarray(x);return dict(mean=float(x.mean()),p95=float(np.percentile(x,95)),max=float(x.max()))
geometry={n:decode(items[n]) for n in names}
with tempfile.TemporaryDirectory() as td:
    td=pathlib.Path(td);(td/'data.js').write_bytes(data);(td/'names.json').write_text(json.dumps(names))
    subprocess.run(['node',str(runtime/'benchmark_010.mjs'),str(td/'data.js'),str(td/'names.json'),str(td/'rig.json')],check=True,cwd=runtime)
    rig=json.loads((td/'rig.json').read_text())
weights={x['name']:(np.array(x['indices']).reshape(-1,4),np.array(x['weights']).reshape(-1,4)) for x in rig['items']}
def mul(a,b):
    av,aw=a[...,:3],a[...,3:];bv,bw=b[...,:3],b[...,3:]
    return np.concatenate([aw*bv+bw*av+np.cross(av,bv),aw*bw-(av*bv).sum(axis=-1,keepdims=True)],axis=-1)
def conjug(a):return a*np.array([-1,-1,-1,1])
def skin(v,idx,w,m):
    assert np.max(abs(w.sum(axis=1)-1))<1e-6
    assert np.max(abs(m[:,:3,:3]@np.transpose(m[:,:3,:3],(0,2,1))-np.eye(3)))<1e-5
    selected=m[idx]; lbs=np.sum(w[:,:,None]*(np.einsum('nkij,nj->nki',selected[:,:,:3,:3],v)+selected[:,:,:3,3]),axis=1)
    qr=Rotation.from_matrix(m[:,:3,:3]).as_quat();tq=np.column_stack([m[:,:3,3],np.zeros(len(m))]);qd=.5*mul(tq,qr)
    r=qr[idx];d=qd[idx];sign=np.where(np.sum(r*r[:,:1],axis=-1)<0,-1,1)*w
    R=np.sum(r*sign[:,:,None],axis=1);D=np.sum(d*sign[:,:,None],axis=1)
    norm=np.linalg.norm(R,axis=1,keepdims=True);assert (norm>1e-8).all()
    R/=norm;D/=norm
    D-=R*np.sum(R*D,axis=1,keepdims=True)
    dq=Rotation.from_quat(R).apply(v)+2*mul(D,conjug(R))[:,:3]
    return lbs,dq
def poly(v,f):
    p=vtk.vtkPoints();p.SetData(numpy_to_vtk(v,deep=True));c=vtk.vtkCellArray()
    arr=np.column_stack([np.full(len(f),3,dtype=np.int64),f]).ravel()
    c.SetCells(len(f),numpy_to_vtkIdTypeArray(arr,deep=True))
    q=vtk.vtkPolyData();q.SetPoints(p);q.SetPolys(c);return q
def intersection_count(a,b):
    v=vtk.vtkCollisionDetectionFilter();v.SetInputData(0,a);v.SetInputData(1,b)
    I=vtk.vtkMatrix4x4();I.Identity();v.SetMatrix(0,I);v.SetMatrix(1,I)
    v.SetBoxTolerance(0);v.SetCellTolerance(0);v.SetCollisionModeToAllContacts();v.Update()
    return int(v.GetNumberOfContacts())
# Verify VTK crossing/not crossing for simple noncoplanar triangles.
tri=np.array([[0.,0.,0.],[1,0,0],[0,1,0]])
cross=np.array([[.2,.2,-1.],[.2,.2,1.],[.7,.2,0.]])
f=np.array([[0,1,2]],dtype=np.int64)
assert intersection_count(poly(tri,f),poly(cross,f))==1
assert intersection_count(poly(tri,f),poly(cross+np.array([2,0,0]),f))==0
top={name:topology(*decode(x)) for name,x in items.items()}
summary={layer:{'structures':sum(x['layer']==layer for x in allitems),'closed_oriented':sum(x['layer']==layer and top[x['name']]['watertight_oriented'] for x in allitems)} for layer in sorted({x['layer'] for x in allitems})}
# Volume of compound muscle+tendon only when welded mesh is closed/oriented.
composites={}
for n in names[6:13]:
    tn='Tendon portion — '+n;v,f=geometry[n];v2,f2=geometry[tn]
    cv=np.concatenate([v,v2]);cf=np.concatenate([f,f2+len(v)])
    composites[n]=(tn,cf,topology(cv,cf),volume(cv,cf))
results=[];verify=[];rest_errors=[]
for pose in rig['poses']:
    m=np.array(pose['matrices']).reshape(-1,4,4).transpose(0,2,1)
    transformed={'LBS':{},'DQS':{}}
    for n in names:
        v,f=geometry[n]; a,b=skin(v,*weights[n],m)
        transformed['LBS'][n]=a;transformed['DQS'][n]=b
        for i,x in next(s['position'] for s in pose['sample'] if s['name']==n):verify.append(np.linalg.norm(a[i]-x))
        if pose['motion']=='rest':rest_errors.extend([np.max(abs(a-v)),np.max(abs(b-v))])
    row={'motion':pose['motion'],'phase':pose['phase'],'models':{},'muscle_volume_constraint_max_displacement_mm':{},'composite_seam_gap_mm':{}}
    transformed['LBS_volume']=dict(transformed['LBS'])
    for n,(tn,cf,ctop,vol0) in composites.items():
        orig=np.concatenate([geometry[n][0],geometry[tn][0]])
        indices,inv=weld_map(orig)
        row['composite_seam_gap_mm'][n]={k:1000*seam_error(np.concatenate([v[n],v[tn]]),indices,inv) for k,v in transformed.items()}
        if ctop['watertight_oriented'] and vol0>1e-12:
            candidate,maximum=volume_correct(np.concatenate([transformed['LBS'][n],transformed['LBS'][tn]]),cf,orig,len(geometry[n][0]))
            transformed['LBS_volume'][n]=candidate[:len(geometry[n][0])]
            transformed['LBS_volume'][tn]=candidate[len(geometry[n][0]):]
            row['muscle_volume_constraint_max_displacement_mm'][n]=maximum*1000
            assert abs(volume(candidate,cf)/vol0-1)<1e-6
    for method,meshes in transformed.items():
        volumes={};edges={}
        for n,v in meshes.items():
            original,f=geometry[n];e=np.unique(np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),axis=1),axis=0)
            l0=np.linalg.norm(original[e[:,1]]-original[e[:,0]],axis=1);l1=np.linalg.norm(v[e[:,1]]-v[e[:,0]],axis=1)
            good=l0>1e-8;edges[n]=stats(abs(l1[good]/l0[good]-1)*100)
            if top[n]['watertight_oriented'] and volume(original,f)>1e-12:volumes[n]=100*(volume(v,f)/volume(original,f)-1)
        for n,(tn,cf,ctop,vol0) in composites.items():
            if ctop['watertight_oriented'] and vol0>1e-12 and row['composite_seam_gap_mm'][n][method]<1e-4:volumes['combined '+n]=100*(volume(np.concatenate([meshes[n],meshes[tn]]),cf)/vol0-1)
        polys={n:poly(v,geometry[n][1]) for n,v in meshes.items() if any(n in pair for pair in pairs)}
        contacts={a+' / '+b:intersection_count(polys[a],polys[b]) for a,b in pairs}
        row['models'][method]=dict(signed_volume_change_pct=volumes,absolute_edge_length_change_pct=edges,intersecting_triangle_pairs=contacts)
    results.append(row)
assert max(verify)<1e-6 and max(rest_errors)<1e-6
result=dict(mesh_asset_sha256=hashlib.sha256(data).hexdigest(),scope='24 actual low-resolution V20 animated anatomical meshes; static HD layer not tested',topology_all_612=summary,selected_topology={n:top[n] for n in names},composite_topology={n:t[2] for n,t in composites.items()},skinning_cpu_check_max_m=max(verify),rest_max_coordinate_difference_m=max(rest_errors),poses=results,limit='DQS and a fixed-tendon geometric signed-volume constraint are graphical candidates, not material models. Closed oriented topology is necessary but not sufficient for valid volume. Muscle/tendon component seams may open during animation; intersection counts are surface-triangle crossing proxies, not penetration volumes, containment, or injury. Named structures can intentionally meet/overlap. Preset poses not independently validated.')
out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
print(json.dumps(summary,indent=2));print('max LBS CPU check',max(verify),'rest',max(rest_errors))
