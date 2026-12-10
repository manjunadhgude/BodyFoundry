#!/usr/bin/env node
// Recompute integrated vertical reaction from V21's archived radial profiles.
// Usage: node 070_profile_reaction_audit.mjs benchmark_020_profiles.json
// No solver rerun; profile data are synthetic Hertz contact output.
import fs from "node:fs";
const input=process.argv[2];
if(!input) throw new Error("usage: node 070_profile_reaction_audit.mjs <profiles.json>");
const data=JSON.parse(fs.readFileSync(input,"utf8"));
if(data.columns.join(",")!=="r_mm,u_z_mm,lumped_pressure_N_per_mm2,hertz_pressure_N_per_mm2,contact,reaction_N") throw new Error("unexpected profile schema");
const nus=[.30,.30,.30,.30,.30,.30,.30,.45,.49,.30,.45,.45,.49,.49,.499,.499];
const rows=data.profiles.map((profile,i)=>{
  const reaction=profile.points.reduce((s,p)=>s+p[5],0);
  const nu=nus[i], E=1, R=100, delta=.01;
  const analytic=4/3*(E/(1-nu*nu))*Math.sqrt(R)*Math.pow(delta,1.5);
  return {case_index:profile.case_index,nu,profile_nodes:profile.points.length,
    reaction_sum_N:reaction,hertz_reference_N:analytic,
    relative_force_error:(reaction-analytic)/analytic};
});
if(rows.length!==16) throw new Error(`expected 16 profiles, got ${rows.length}`);
const fine=rows[9], standard499=rows[14], bbar499=rows[15];
if(Math.abs(fine.relative_force_error)>=.01) throw new Error("case 9 source gate failed");
if(Math.abs(bbar499.relative_force_error)>=.03) throw new Error("B-bar nu=.499 source gate failed");
if(Math.abs(bbar499.relative_force_error)>=Math.abs(standard499.relative_force_error)) throw new Error("B-bar improvement source gate failed");
const result={method:"sum archived nodal reactions; compare with analytic Hertz half-space force",
  input_file:input,profile_count:rows.length,rows,
  max_absolute_relative_error:Math.max(...rows.map(r=>Math.abs(r.relative_force_error))),
  checks:{case9_below_1_percent:Math.abs(fine.relative_force_error)<.01,
    bbar_nu_0499_below_3_percent:Math.abs(bbar499.relative_force_error)<.03,
    bbar_improves_over_standard_nu_0499:Math.abs(bbar499.relative_force_error)<Math.abs(standard499.relative_force_error)},
  limitation:"Archived synthetic profiles only. No FE solver rerun, biological material data, or physiological validation."};
console.log(JSON.stringify(result,null,2));
