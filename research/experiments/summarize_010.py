"""Compact aggregate report from benchmark_010.py's full numeric output."""
import json,pathlib,sys,numpy as np
d=json.load(open(sys.argv[1]));models=['LBS','DQS','LBS_volume'];pose=[x for x in d['poses'] if x['motion']!='rest']
def aggregate(m):
    vals=[abs(v) for p in pose for n,v in p['models'][m]['signed_volume_change_pct'].items() if n.startswith('combined')]
    return {'muscle_tendon_composite_measurements':len(vals),'mean_abs_enclosed_signed_volume_error_pct':float(np.mean(vals)),'max_abs_enclosed_signed_volume_error_pct':float(np.max(vals))}
s={k:v for k,v in d.items() if k!='poses'}
s['model_summary']={m:aggregate(m) for m in models}
s['max_muscle_volume_constraint_displacement_mm']=max(x for q in d['poses'] for x in q['muscle_volume_constraint_max_displacement_mm'].values())
s['max_composite_seam_gap_mm']=max(x for q in d['poses'] for y in q['composite_seam_gap_mm'].values() for x in y.values())
s['selected_pose_details']=[{**{k:v for k,v in q.items() if k!='models'},'models':{m:{k:v for k,v in j.items() if k!='absolute_edge_length_change_pct'} for m,j in q['models'].items()}} for q in d['poses'] if q['motion']=='rest' or q['phase']==.5]
s['per_pose_collision_counts']=[{'motion':q['motion'],'phase':q['phase'],'models':{m:j['intersecting_triangle_pairs'] for m,j in q['models'].items()}} for q in d['poses']]
pathlib.Path(sys.argv[2]).write_text(json.dumps(s,indent=2,allow_nan=False)+'\n')
