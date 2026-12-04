"""Research only: source-model kinematic reconstruction and measured Achilles geometry.
Requires numpy, scipy; inputs are original downloads, not bundled or republished.
"""
import argparse, csv, hashlib, io, json, pathlib, zipfile
import xml.etree.ElementTree as ET
import numpy as np
from scipy.spatial.transform import Rotation

def sha(path):
    return hashlib.file_digest(open(path,"rb"),"sha256").hexdigest()

def stats(values,scale=1):
    x=np.asarray(values,dtype=float)*scale
    return dict(n=int(x.size),mean=float(np.mean(x)),rmse=float(np.sqrt(np.mean(x*x))),
                median=float(np.median(x)),p95=float(np.percentile(x,95)),max=float(np.max(x)))

def xsens(path):
    with zipfile.ZipFile(path) as z:
        names=[n for n in z.namelist() if n.endswith(".mvnx")]
        assert len(names)==1
        root=ET.fromstring(z.read(names[0]))
    ns={"m":root.tag.split("}")[0][1:]}
    s=root.find("m:subject",ns)
    segments=list(s.find("m:segments",ns))
    # Frame arrays follow segment ID, starting at 1.
    labels=[e.attrib["label"] for e in segments]
    assert [int(e.attrib["id"]) for e in segments]==list(range(1,len(labels)+1))
    ids={l:i for i,l in enumerate(labels)}
    points={}
    for seg in segments:
        for p in seg.findall("m:points/m:point",ns):
            points[(seg.attrib["label"],p.attrib["label"])]=np.fromstring(p.findtext("m:pos_b",namespaces=ns),sep=" ")
    joints=[]
    for j in s.find("m:joints",ns):
        a,b=[c.text.split("/") for c in j]
        joints.append((j.attrib["label"],ids[a[0]],ids[b[0]],points[tuple(a)],points[tuple(b)]))
    frames=[f for f in s.find("m:frames",ns) if f.attrib["type"]=="normal"]
    t=np.array([int(f.attrib["time"]) for f in frames])
    assert np.all(np.diff(t)>0)
    q=np.array([np.fromstring(f.findtext("m:orientation",namespaces=ns),sep=" ") for f in frames]).reshape(-1,len(labels),4)
    p=np.array([np.fromstring(f.findtext("m:position",namespaces=ns),sep=" ") for f in frames]).reshape(-1,len(labels),3)
    assert np.isfinite(q).all() and np.isfinite(p).all()
    qnorm=np.linalg.norm(q,axis=2)
    # MVNX orientation quaternion order w,x,y,z; global segment orientation.
    R=Rotation.from_quat(q[:,:,[1,2,3,0]].reshape(-1,4)).as_matrix().reshape(-1,len(labels),3,3)
    rotate=lambda m,v:np.einsum("nij,j->ni",m,v)
    # Reconstruct child positions using parent and child local joint offsets and source orientations.
    pos=np.full_like(p,np.nan); pos[:,ids["Pelvis"]]=p[:,ids["Pelvis"]]
    raw_gaps=[]; gap_by_joint={}; closure=[]; pending=joints.copy()
    while pending:
        progress=False
        for j in pending[:]:
            name,a,b,u,v=j
            if not np.isfinite(pos[:,a]).all():continue
            assert np.isnan(pos[:,b]).all()
            off_a,off_b=rotate(R[:,a],u),rotate(R[:,b],v)
            gap=np.linalg.norm(p[:,a]+off_a-p[:,b]-off_b,axis=1)
            raw_gaps.append(gap);gap_by_joint[name]=stats(gap,1000)
            pos[:,b]=pos[:,a]+off_a-off_b
            closure.append(np.linalg.norm(pos[:,a]+off_a-pos[:,b]-off_b,axis=1))
            pending.remove(j);progress=True
        if not progress:raise ValueError("joint graph not a rooted tree")
    assert np.isfinite(pos).all()
    errors=np.linalg.norm(pos-p,axis=2)[:,1:]
    # Least-squares translation of the entire connected skeleton, with orientations fixed.
    # This minimizes all-segment positional loss without changing any joint gap.
    # Unlike the anchored method, this may move the pelvis; not an anatomical correction.
    delta=np.mean(p-pos,axis=1,keepdims=True)
    opt=pos+delta
    opt_error=np.linalg.norm(opt-p,axis=2)
    anchor_all=np.linalg.norm(pos-p,axis=2)
    assert np.sum(opt_error**2)<=np.sum(anchor_all**2)+1e-10
    opt_gaps=[]
    for _,a,b,u,v in joints:
        opt_gaps.append(np.linalg.norm(opt[:,a]+rotate(R[:,a],u)-opt[:,b]-rotate(R[:,b],v),axis=1))
    return {"input_sha256":sha(path),"frames":len(frames),"segments":len(labels),"joints":len(joints),
            "nominal_hz":int(s.attrib["frameRate"]),"time_span_s":float((t[-1]-t[0])/1000),
            "quaternion_norm_error":stats(abs(qnorm-1)),
            "source_joint_gap_mm":stats(np.array(raw_gaps),1000),
            "reconstruction_segment_error_mm":stats(errors,1000),
            "reconstruction_joint_gap_mm":stats(np.array(closure),1000),
            "anchored_all_segment_error_mm":stats(anchor_all,1000),
            "least_squares_all_segment_error_mm":stats(opt_error,1000),
            "least_squares_joint_gap_mm":stats(np.array(opt_gaps),1000),
            "least_squares_pelvis_shift_mm":stats(np.linalg.norm(delta[:,0],axis=1),1000),
            "joint_gap_by_name_mm":gap_by_joint,
            "reconstruction_error_by_segment_mm":{label:stats(np.linalg.norm(pos[:,i]-p[:,i],axis=1),1000) for i,label in enumerate(labels) if i}}

def achilles(path):
    # Published authors' aggregation: average four ultrasound moment arms;
    # mean left/right foot lengths. All length units in original files are cm.
    with zipfile.ZipFile(path) as z:
        def row(folder,subject,suffix):
            filename=f"Achilles Tendon/{folder}/Subject{subject}_{suffix}.csv"
            return next(csv.DictReader(io.StringIO(z.read(filename).decode("utf-8-sig"))))
        subjects=[]; target=[]; x=[]
        for i in range(1,25):
            u=row("ImageJ",i,"ImageJ"); m=row("Morphometrics",i,"Morphometrics")
            fields=[f"{s}_Ankle_{side}_MomentArm" for s in ("Left","Right") for side in ("Lat","Med")]
            y=float(np.mean([float(u[k]) for k in fields]))
            foot=float(np.mean([float(m[k]) for k in ("Foot_Length_L","Foot_Length_R")]))
            h=float(m["Height"])
            assert y>0 and foot>0 and h>0
            subjects.append(i);target.append(y);x.append([h,foot])
    y=np.array(target);x=np.array(x)
    # Predefined simple candidates: cohort mean, height-only, foot-only, both.
    # Refit all parameters inside each held-out subject fold.
    results={}
    for name,cols in [("mean",[]),("height",[0]),("foot_length",[1]),("height_plus_foot",[0,1])]:
        predictions=[]
        for test in range(len(y)):
            train=np.arange(len(y))!=test
            A=np.column_stack([np.ones(len(y)),x[:,cols]])
            beta=np.linalg.lstsq(A[train],y[train],rcond=None)[0]
            predictions.append(A[test]@beta)
        pred=np.array(predictions); d=abs(pred-y)
        # For a fixed externally given joint torque, moment arm error induces
        # inverse-proportional estimated tendon force error (not measured force).
        results[name]={"absolute_moment_arm_error_mm":stats(d,10),
                        "implied_relative_force_error_percent":stats(abs(y/pred-1),100)}
    return {"input_sha256":sha(path),"subjects":len(y),
            "observed_moment_arm_range_mm":[float(y.min()*10),float(y.max()*10)],
            "leave_one_subject_out":results}

if __name__=="__main__":
    pa=argparse.ArgumentParser()
    pa.add_argument("--achilles",type=pathlib.Path,required=True)
    pa.add_argument("--xsens",type=pathlib.Path,nargs="+",required=True)
    args=pa.parse_args()
    print(json.dumps({"scope":"Research-only; geometry and source-model consistency, NOT physiological/clinical validation.",
                      "achilles":achilles(args.achilles),
                      "xsens":{p.name:xsens(p) for p in args.xsens}},indent=2,allow_nan=False))
