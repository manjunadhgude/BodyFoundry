// Export actual V20 rig skin weights and pose transforms for a local research audit.
import fs from 'node:fs';
import vm from 'node:vm';
import * as T from 'three';
import {makeRig,motionPose} from './motion-rig.mjs';
const ctx={window:{}};vm.runInNewContext(fs.readFileSync(process.argv[2],'utf8'),ctx);
const names=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));
const scene=new T.Scene(),rig=makeRig(scene),items=[];
const decode=(s,C)=>new C(Uint8Array.from(Buffer.from(s,'base64')).buffer);
for(const name of names){
 const item=ctx.window.BF_ANATOMY.find(x=>x.name===name);
 if(!item)throw Error(name);
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(decode(item.v,Float32Array),3));
 g.setIndex(new T.BufferAttribute(decode(item.i,Uint32Array),1));
 const mesh=rig.attach(g,item,new T.MeshBasicMaterial());
 items.push({name,mesh,indices:Array.from(g.attributes.skinIndex.array),weights:Array.from(g.attributes.skinWeight.array)});
}
const poses=[];
for(const motion of ['rest','curl','squat']){
 for(const phase of motion==='rest'?[0]:[0,.1,.2,.3,.4,.5]){
  if(motion==='rest')rig.reset();else rig.pose(motionPose(motion,phase,'excellent'));
  scene.updateMatrixWorld(true);rig.skeleton.update();
  const matrices=Array.from(rig.skeleton.boneMatrices);
  // Independently verify Python LBS implementation against actual Three.js CPU skin transforms.
  const sample=items.map(({name,mesh})=>({name,position:[0,Math.floor(mesh.geometry.attributes.position.count/2),mesh.geometry.attributes.position.count-1].map(i=>{
    const v=new T.Vector3().fromBufferAttribute(mesh.geometry.attributes.position,i);
    return [i,mesh.applyBoneTransform(i,v).toArray()];
  })}));
  poses.push({motion,phase,matrices,sample});
 }
}
fs.writeFileSync(process.argv[4],JSON.stringify({items:items.map(({name,indices,weights})=>({name,indices,weights})),poses}));
