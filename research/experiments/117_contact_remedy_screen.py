#!/usr/bin/env python3
"""B117 exact geometric contact remedy screen; no FE solve or re-equilibration.
Usage: python b117_contact_remedy_screen.py profiles.json results.json output.json
"""
import json, pathlib, sys
p=json.loads(pathlib.Path(sys.argv[1]).read_text())
q=json.loads(pathlib.Path(sys.argv[2]).read_text())
rows=[]
for prof, case in zip(p['profiles'], q['hertz_cases']):
    pts=prof['points']; R=float(case['indenter_radius_mm']); d=float(case['indentation_mm']); best=0.0; where=None
    for j,(a,b) in enumerate(zip(pts,pts[1:])):
        r0,u0=map(float,a[:2]); r1,u1=map(float,b[:2]); slope=(u1-u0)/(r1-r0)
        for r in (r0,r1,-R*slope):
            if r0 <= r <= r1:
                gap=d-r*r/(2*R)-(u0+slope*(r-r0))
                if gap>best: best=gap; where=(j,r)
    rows.append({'case_index':prof['case_index'],'baseline_exact_gap_mm':best,'minimum_local_lift_mm':best,'ideal_curved_geometry_gap_mm':0.0,'worst_interval_and_radius':where,'force_relative_error':case['force_relative_error']})
assert len(rows)==16 and all(x['baseline_exact_gap_mm']>0 for x in rows)
assert all(x['ideal_curved_geometry_gap_mm']==0 for x in rows)
out={'experiment':117,'classification':'Analytical post-processing only; not FE solver validation.','cases':rows,'maximum_baseline_gap_mm':max(x['baseline_exact_gap_mm'] for x in rows),'maximum_minimum_local_lift_mm':max(x['minimum_local_lift_mm'] for x in rows)}
pathlib.Path(sys.argv[3]).write_text(json.dumps(out,indent=2)+'\\n')
print('cases:',len(rows),'baseline failures:',sum(x['baseline_exact_gap_mm']>0 for x in rows),'max gap mm:',out['maximum_baseline_gap_mm'])
