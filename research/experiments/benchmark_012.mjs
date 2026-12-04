// Actual V20 rigid bone transforms and joint anchors (research only).
import fs from 'node:fs';
import vm from 'node:vm';
import * as T from 'three';
import {makeRig,motionPose} from './motion-rig.mjs';
const ctx={window:{}};vm.runInNewContext(fs.readFileSync(process.argv[2],'utf8'),ctx);
const scene=new T.Scene(),rig=makeRig(scene),items=[];
for(const name of ['Femur.l','Tibia.l','Femur.r','Tibia.r','Patella.l','Patella.r']){
 const item=ctx.window.BF_ANATOMY.find(x=>x.name===name);
 const v=new Float32Array(Uint8Array.from(Buffer.from(item.v,'base64')).buffer);
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(v,3));
 const mesh=rig.attach(g,item,new T.MeshBasicMaterial());
 const si=g.attributes.skinIndex,sw=g.attributes.skinWeight,idx=si.getX(0);
 for(let i=0;i<si.count;i++){if(si.getX(i)!==idx||sw.getX(i)!==1)throw Error('nonrigid '+name)}
 items.push({name,idx});
}
const poses=[];
for(let i=0;i<=200;i++){
 const phase=i/200;rig.pose(motionPose('squat',phase,'excellent'));
 scene.updateMatrixWorld(true);rig.skeleton.update();
 poses.push({phase,matrices:Array.from(rig.skeleton.boneMatrices),world:Object.fromEntries(Object.entries(rig.world).map(([k,v])=>[k,v.pos.toArray()])), q:Object.fromEntries(Object.entries(rig.world).map(([k,v])=>[k,v.q.toArray()]))});
}
rig.reset();scene.updateMatrixWorld(true);rig.skeleton.update();
fs.writeFileSync(process.argv[3],JSON.stringify({items,poses,restMatrices:Array.from(rig.skeleton.boneMatrices)}));
