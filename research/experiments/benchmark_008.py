"""Research-only geometric inverse kinematics on BodyFoundry V20 poseCapture, using REHAB24-6.
Usage: python benchmark_008.py SEGMENTATION_CSV EX6_NPY_DIR RIG_RUNTIME OUTPUT_JSON
RIG_RUNTIME contains V20 source motion-rig.mjs, contact-solver.mjs, contact-spec.mjs
and node_modules/three. No source frames or participant-level outputs are published.
"""
import hashlib,json,sys,pathlib,tempfile,subprocess,shutil
import numpy as np
import pandas as pd
csv,directory,runtime,out=sys.argv[1:]
assert hashlib.md5(open(csv,'rb').read()).hexdigest()=='90b8fbd7445dd050bf27b17126c78fbe'
d=pd.read_csv(csv,sep=';')
d=d[(d.exercise_id==6)&(d.mocap_erroneous==0)]
assert len(d)==191 and d.person_id.nunique()==9
runtime=pathlib.Path(runtime).resolve()
shutil.copyfile(pathlib.Path(__file__).with_suffix('.mjs'),runtime/'benchmark_008.mjs')
def unit(v):
    n=np.linalg.norm(v)
    assert n>1e-8
    return v/n
up=np.array([0.,1.,0.])
def basis(x,y):
    y=unit(y);x=unit(x-y*np.dot(x,y));z=np.cross(x,y)
    return np.stack([x,y,z],axis=1)
def stats(values,scale=1000):
    x=np.asarray(values)*scale
    return dict(mean=float(x.mean()),p95=float(np.percentile(x,95)),max=float(x.max()))
# Actual V20 node lengths calculated from the rig's rest geometry.
leg_target=float(subprocess.check_output(['node','--input-type=module','-e',"import * as T from 'three';import {makeRig} from './motion-rig.mjs';const r=makeRig(new T.Scene());console.log(r.rest.Lthigh.len+r.rest.Lshin.len)"],cwd=runtime))
clips=[];cache={}
for row in d.itertuples():
    if row.video_id not in cache:
        a=np.load(pathlib.Path(directory)/(row.video_id+'-30fps.npy'),allow_pickle=False)
        assert a.shape[1:]==(26,4) and np.allclose(a[:,:,3],1)
        a=a[:,:,:3]
        leg=np.median(sum(np.linalg.norm(a[:,j]-a[:,k],axis=1) for j,k in [(16,17),(17,18),(21,22),(22,23)])/2)
        cache[row.video_id]=(a,leg_target/leg)
    a,scale=cache[row.video_id]
    start=row.first_frame-1;stop=row.last_frame
    assert 0<=start<stop<=len(a)
    indices=sorted(set(range(start,stop,3))|{stop-1})
    raw=a[indices]
    M=basis(raw[0,16]-raw[0,21],up).T
    points=raw@M.T
    frames=[]
    for p in points:
        # Lateral hip span + world vertical cannot determine sagittal pelvic tilt.
        # This is an explicit proxy, not an actual pelvis orientation.
        pelvis=basis(p[16]-p[21],up)
        torso=basis(p[7]-p[12],(p[7]+p[12])/2-p[0])
        f={'pelvis':pelvis.ravel().tolist(),'torso':torso.ravel().tolist()}
        for s,ids in [('L',(7,8,9,16,17,18,19)),('R',(12,13,14,21,22,23,24))]:
            shoulder,elbow,wrist,hip,knee,ankle,toe=ids
            for name,j,k in [('arm',shoulder,elbow),('fore',elbow,wrist),('thigh',hip,knee),('shin',knee,ankle),('foot',ankle,toe)]:
                f[s+name]=unit(p[k]-p[j]).tolist()
        frames.append(f)
    allpts=a[start:stop]@M.T
    source=(allpts[:,[0,18,23]]*scale).tolist()
    def knee_angle(p,h,k,f):
        a=p[:,k]-p[:,h]; b=p[:,f]-p[:,k]
        return np.degrees(np.arccos(np.clip(np.sum(a*b,axis=1)/(np.linalg.norm(a,axis=1)*np.linalg.norm(b,axis=1)),-1,1)))
    knees=np.stack([knee_angle(allpts,*ids) for ids in [(16,17,18),(21,22,23)]],axis=1).tolist()
    clips.append(dict(frames=frames,times=[(i-start)/30 for i in indices],source=source,evalTimes=[i/30 for i in range(stop-start)],sourceKnees=knees,sourceLegPoints=(allpts[:,[16,17,18,21,22,23]]*scale).tolist(),correctness=int(row.correctness)))
with tempfile.TemporaryDirectory() as td:
    inp=pathlib.Path(td)/'input.json'; output=pathlib.Path(td)/'out.json'
    inp.write_text(json.dumps(clips,separators=(',',':')))
    subprocess.run(['node',str(runtime/'benchmark_008.mjs'),str(inp),str(output)],check=True,cwd=runtime)
    r=json.loads(output.read_text())

def summarize(rows):
    result={}
    for name in ['translated','ik_unbounded','ik_0deg','ik_2deg','ik_5deg','ik_0deg_plane','ik_2deg_plane']:
        a=[x['models'][name] for x in rows]
        result[name]={label:stats([v[key] for v in a],scale) for label,key,scale in [
          ('ankle_trajectory_error_mm','endpoints',1000),('knee_angle_error_deg','angles',1),
          ('segment_length_absolute_error_mm','lengthError',1000),('ankle_cue_residual_mm','cueResidual',1000),
          ('change_from_baseline_knee_angle_deg','change',1),('knee_trajectory_error_mm','kneePositions',1000)]}
        planes=[v for item in a for v in item['planeErrors'] if v is not None]
        result[name]['bend_plane_direction_error_deg']={**stats(planes,1),'valid_count':len(planes)}
        z=np.array([v['angleBoundViolation'] for v in a])
        if z.size:result[name]['source_angle_bound_violation_deg']=stats(z,1)
        z=np.array([v['planeDegenerate'] for v in a])
        if z.size:result[name]['degenerate_bend_plane_count']=int(z.sum())
    return result
result=dict(source='10.5281/zenodo.13305826',subjects=9,repetitions=len(clips),frames=len(r),keyframe_count=sum(x['isKey'] for x in r),rig_sha256=hashlib.sha256((runtime/'motion-rig.mjs').read_bytes()).hexdigest(),solver_sha256=hashlib.sha256((runtime/'contact-solver.mjs').read_bytes()).hexdigest(),all=summarize(r),keyframes=summarize([x for x in r if x['isKey']]),interpolated_frames=summarize([x for x in r if not x['isKey']]),by_source_label={str(k):summarize([x for x in r if x['correctness']==k]) for k in [0,1]},limitations='Geometric two-link solver only. Source-derived angle tolerance, not anatomical joint limits or clinical safety. Position and angle cues exclusively from 10 Hz keyframes; no true contact, collision, force, tissue deformation, or clinician review. Reconstruction not unobserved-person prediction.')
for name,v in result['all'].items():
    assert v['segment_length_absolute_error_mm']['max']<1e-5,name
pathlib.Path(out).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
print(json.dumps(result['interpolated_frames'],indent=2))
