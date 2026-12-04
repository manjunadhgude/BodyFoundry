// Research-only geometric inverse kinematics experiment. No clinical joint limits.
import fs from 'node:fs';
import * as T from 'three';
import {makeRig} from './motion-rig.mjs';
import {solveTwoLink} from './contact-solver.mjs';
const input=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const rig=makeRig(new T.Scene());
const V=a=>new T.Vector3(...a), vec=n=>rig.world[n].pos.clone();
const angle=(a,b)=>a.angleTo(b)*180/Math.PI;
const clamp=T.MathUtils.clamp;
const models=['translated','ik_unbounded','ik_0deg','ik_2deg','ik_5deg','ik_0deg_plane','ik_2deg_plane'];
const results=[];
for(const clip of input){
 const {frames,times,source,evalTimes,sourceKnees,sourceLegPoints,correctness}=clip;
 let initial=null,source0=null,initialKnee=null,sourceKnee0=null;
 for(let i=0;i<source.length;i++){
  const t=evalTimes[i];rig.poseCapture(frames,t/times.at(-1),times);
  const names=['pelvis','Lfoot','Rfoot'], rigp=names.map(vec), src=source[i].map(V);
  if(!initial){initial=rigp.map(x=>x.clone());source0=src.map(x=>x.clone());initialKnee=[vec('Lshin'),vec('Rshin')];sourceKnee0=[V(sourceLegPoints[i][1]),V(sourceLegPoints[i][4])]}
  const delta=rigp.map((x,k)=>x.clone().sub(initial[k]));
  const truth=src.map((x,k)=>x.clone().sub(source0[k]));
  const hi=Math.max(1,times.findIndex(x=>x>=t-1e-10)),lo=hi-1,u=(t-times[lo])/(times[hi]-times[lo]);
  const ai=Math.round(times[lo]*30),bi=Math.round(times[hi]*30);
  const cue=source[ai].map((x,k)=>V(x).lerp(V(source[bi][k]),u).sub(source0[k]));
  const shift=cue.reduce((a,x,k)=>a.add(x.clone().sub(delta[k])),new T.Vector3()).divideScalar(3);
  const output={correctness,isKey:times.some(x=>Math.abs(x-t)<1e-10),models:{}};
  for(const name of models){
   const endpoints=[],angles=[],lengthError=[],cueResidual=[],change=[],angleBoundViolation=[],planeDegenerate=[],kneePositions=[],planeErrors=[];
   for(let j=0;j<2;j++){
    const s=j===0?'L':'R',a=rig.rest[s+'thigh'].len,b=rig.rest[s+'shin'].len;
    const hip=vec(s+'thigh').add(shift),hint=vec(s+'shin').add(shift),baseAnkle=vec(s+'foot').add(shift);
    const target=initial[j+1].clone().add(cue[j+1]);
    const refAngle=sourceKnees[i][j],cueAngle=sourceKnees[ai][j]*(1-u)+sourceKnees[bi][j]*u;
    const baseAngle=angle(hint.clone().sub(hip),baseAnkle.clone().sub(hint));
    let knee=hint,ankle=baseAnkle;
    let tol=null;
    if(name!=='translated'){
     const d=target.clone().sub(hip),raw=d.length();
     if(raw<1e-9)d.set(0,-1,0);else d.divideScalar(raw);
     const pole=hint.clone().sub(hip);pole.addScaledVector(d,-pole.dot(d));
     planeDegenerate.push(pole.lengthSq()<1e-12?1:0);
     if(name!=='ik_unbounded'){
      tol=Number(name.match(/_(\d+)deg/)[1]);
      // Only an experimental bound around measured source segment flexion.
      // This is NOT a human anatomical or safe-range limit.
      const r=theta=>Math.sqrt(Math.max(0,a*a+b*b+2*a*b*Math.cos(theta*Math.PI/180)));
      const minReach=r(clamp(cueAngle+tol,0,180)),maxReach=r(clamp(cueAngle-tol,0,180));
      const reach=clamp(raw,minReach,maxReach);
      let bendHint=hint;
      if(name.endsWith('_plane')){
       const getNormal=index=>{
        const q=sourceLegPoints[index].slice(3*j,3*j+3).map(V);
        return q[1].clone().sub(q[0]).normalize().cross(q[2].clone().sub(q[1]).normalize());
       }
       const na=getNormal(ai),nb=getNormal(bi);
       if(na.length()>0.1&&nb.length()>0.1){
        const n=na.normalize().lerp(nb.normalize(),u),pole=d.clone().cross(n);
        if(pole.lengthSq()>1e-12)bendHint=hip.clone().add(pole.normalize());
       }
      }
      // Existing solver also prevents exact straight/folded singularities.
      const solved=solveTwoLink(hip,hip.clone().addScaledVector(d,reach),bendHint,a,b);
      knee=solved.knee;ankle=solved.end;
     }else{
      const solved=solveTwoLink(hip,target,hint,a,b);knee=solved.knee;ankle=solved.end;
     }
    }
    const theta=angle(knee.clone().sub(hip),ankle.clone().sub(knee));
    endpoints.push(ankle.clone().sub(initial[j+1]).distanceTo(truth[j+1]));
    angles.push(Math.abs(theta-refAngle));
    const sourceLeg=sourceLegPoints[i].slice(3*j,3*j+3).map(V);
    const kTruth=sourceLeg[1].clone().sub(sourceKnee0[j]);
    kneePositions.push(knee.clone().sub(initialKnee[j]).distanceTo(kTruth));
    const srcU=sourceLeg[1].clone().sub(sourceLeg[0]).normalize(),srcV=sourceLeg[2].clone().sub(sourceLeg[1]).normalize();
    const candidateU=knee.clone().sub(hip).normalize(),candidateV=ankle.clone().sub(knee).normalize();
    const n1=srcU.cross(srcV),n2=candidateU.cross(candidateV);
    // Near-straight/folded proxy normals are ill-conditioned. Numerical threshold only.
    planeErrors.push(n1.length()>0.1&&n2.length()>0.1?angle(n1,n2):null);

    lengthError.push(Math.abs(hip.distanceTo(knee)-a),Math.abs(knee.distanceTo(ankle)-b));
    cueResidual.push(ankle.distanceTo(target));
    change.push(Math.abs(theta-baseAngle));
    if(tol!==null)angleBoundViolation.push(Math.max(0,Math.abs(theta-cueAngle)-tol));
   }
   output.models[name]={endpoints,angles,lengthError,cueResidual,change,angleBoundViolation,planeDegenerate,kneePositions,planeErrors};
  }
  results.push(output);
 }
}
fs.writeFileSync(process.argv[3],JSON.stringify(results));
