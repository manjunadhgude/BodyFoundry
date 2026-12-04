// Research-only: execute actual V20 retargeting function and compare joint trajectories.
// Usage: node benchmark_007.mjs input.json output.json
// Place beside original V20 motion-rig.mjs, contact-solver.mjs, contact-spec.mjs; install three.
import fs from 'node:fs';
import * as T from 'three';
import {makeRig} from './motion-rig.mjs';
const input=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const rig=makeRig(new T.Scene());
const V=a=>new T.Vector3(...a), vec=(n)=>rig.world[n].pos.clone();
const results=[];
for(const clip of input){
 const {frames,times,source,evalTimes,sourceKnees,correctness}=clip;
 let initial=null, source0=null;
 for(let i=0;i<source.length;i++){
  const t=evalTimes[i];
  rig.poseCapture(frames,t/times.at(-1),times);
  const rigp=[vec('pelvis'),vec('Lfoot'),vec('Rfoot')];
  const src=source[i].map(V);
  // Positions only, canonical source axes, globally scaled to the target leg length.
  if(!initial){initial=rigp.map(x=>x.clone());source0=src.map(x=>x.clone())}
  const delta=rigp.map((x,k)=>x.clone().sub(initial[k]));
  const truth=src.map((x,k)=>x.clone().sub(source0[k]));
  // Root-translation correction candidates, not claimed as anatomical contact solvers.
  const hi=Math.max(1,times.findIndex(x=>x>=t-1e-10));
  const lo=hi-1, u=(t-times[lo])/(times[hi]-times[lo]);
  const keyA=source[Math.round(times[lo]*30)].map(V),keyB=source[Math.round(times[hi]*30)].map(V);
  const cue=keyA.map((x,k)=>x.lerp(keyB[k],u).sub(source0[k]));
  const rootCorrection=cue[0].clone().sub(delta[0]);
  const ankleCorrection=cue[1].clone().sub(delta[1]).add(cue[2].clone().sub(delta[2])).multiplyScalar(.5);
  const errors=(c)=>delta.map((x,k)=>x.clone().add(c).distanceTo(truth[k]));
  const separation=rigp[1].clone().sub(rigp[2]).distanceTo(src[1].clone().sub(src[2]));
  const angle=(a,b)=>a.angleTo(b)*180/Math.PI;
  const kneeErr=['L','R'].map(s=> Math.abs(angle(rig.end(s+'thigh').sub(vec(s+'thigh')),rig.end(s+'shin').sub(vec(s+'shin')))-sourceKnees[i][s==='L'?0:1]));
  results.push({correctness,isKey:times.some(x=>Math.abs(x-t)<1e-10),baseline:errors(new T.Vector3()),measuredRoot:errors(rootCorrection),ankleTranslation:errors(ankleCorrection),jointLeastSquares:errors(rootCorrection.clone().addScaledVector(ankleCorrection,2).divideScalar(3)),separation,kneeErr,rootCorrection:rootCorrection.length(),ankleCorrection:ankleCorrection.length()});
 }
}
fs.writeFileSync(process.argv[3],JSON.stringify(results));
