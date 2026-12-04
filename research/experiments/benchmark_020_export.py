"""Lossless compact profile export. Usage: python benchmark_020_export.py FULL_JSON OUTPUT_DIR."""
import sys,pathlib,json
p=pathlib.Path(sys.argv[2]);p.mkdir(exist_ok=True)
j=json.loads(pathlib.Path(sys.argv[1]).read_text())
profile_cols=['r_mm','u_z_mm','lumped_pressure_N_per_mm2','hertz_pressure_N_per_mm2','contact','reaction_N']
profiles=[]
for i,x in enumerate(j['hertz_cases']):
 profile=x.pop('radial_profile')
 packed=[[r[k] for k in profile_cols] for r in profile]
 assert [dict(zip(profile_cols,v)) for v in packed]==profile
 profiles.append(dict(case_index=i,points=packed))
 x['radial_profile_case_index']=i
name='benchmark_020_profiles.json'
(p/name).write_text(json.dumps({'columns':profile_cols,'profiles':profiles},separators=(',',':'),allow_nan=False)+'\n')
j['radial_profiles_file']=name
(p/'benchmark_020_results.json').write_text(json.dumps(j,indent=2,allow_nan=False)+'\n')
