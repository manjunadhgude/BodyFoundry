"""Research-only direct audit of BodyFoundry V20 poseCapture, using REHAB24-6.
Usage: python benchmark_007.py SEGMENTATION_CSV EX6_NPY_DIR RIG_RUNTIME OUTPUT_JSON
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
shutil.copyfile(pathlib.Path(__file__).with_suffix('.mjs'),runtime/'benchmark_007.mjs')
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
    clips.append(dict(frames=frames,times=[(i-start)/30 for i in indices],source=source,evalTimes=[i/30 for i in range(stop-start)],sourceKnees=knees,correctness=int(row.correctness)))
with tempfile.TemporaryDirectory() as td:
    inp=pathlib.Path(td)/'input.json'; output=pathlib.Path(td)/'out.json'
    inp.write_text(json.dumps(clips,separators=(',',':')))
    subprocess.run(['node',str(runtime/'benchmark_007.mjs'),str(inp),str(output)],check=True,cwd=runtime)
    r=json.loads(output.read_text())
def summarize(rows):
    result={}
    for model in ['baseline','measuredRoot','ankleTranslation','jointLeastSquares']:
        x=np.array([row[model] for row in rows])
        result[model]={k:stats(x[:,i]) for i,k in enumerate(['pelvis_trajectory','left_ankle_trajectory','right_ankle_trajectory'])}
        result[model]['pooled_ankle_trajectory']=stats(x[:,1:])
    result['ankle_separation_vector_error_mm']=stats([row['separation'] for row in rows])
    result['knee_direction_angle_error_deg']=stats([row['kneeErr'] for row in rows],1)
    return result
result=dict(source='10.5281/zenodo.13305826',subjects=9,repetitions=len(clips),frames=len(r),target_leg_length_m=leg_target,rig_sha256=hashlib.sha256((runtime/'motion-rig.mjs').read_bytes()).hexdigest(),units='target-rig mm (uniform subject-specific scaling), except angles in degrees',all=summarize(r),keyframes=summarize([x for x in r if x['isKey']]),interpolated_frames=summarize([x for x in r if not x['isKey']]),keyframe_count=sum(x['isKey'] for x in r),by_source_label={str(k):summarize([row for row in r if row['correctness']==k]) for k in [0,1]},limitations='Research-only source-coordinate trajectory audit; 10 Hz keyframes plus held-out 30 Hz intermediate frames, not held-out person pose prediction or clinical motion validation. Relative initial frame translation removed; fixed target body proportions, pelvis orientation proxy, no true ground contacts, ground reaction forces, mesh collision or tissue deformation. Translation candidates use measured 10 Hz position cues with linear interpolation at intermediate times; not deployable without position inputs.')
assert result['keyframes']['knee_direction_angle_error_deg']['max']<1e-4
pathlib.Path(out).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ('by_source_label','keyframes','interpolated_frames')},indent=2))
