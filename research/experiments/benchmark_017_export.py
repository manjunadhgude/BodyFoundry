"""Lossless compact export of replay results. Usage: python benchmark_017_export.py FULL_JSON OUTPUT_DIR"""
import sys,pathlib,json
src,p=map(pathlib.Path,sys.argv[1:]);p.mkdir(exist_ok=True)
r=json.loads(src.read_text());pairs=list(r['summary'])
metrics=['n','min_mm','p05_mm','median_mm','within_1mm_fraction','within_2mm_fraction']
def pack(x):
 return [x['row_index'],x['time_s'],x['tf_deg_mm'],x['tibia_native_to_femur_fixed_world'],
  [[x['pairs'][k]['crossing_pairs'],*[ [x['pairs'][k][direction][m] for m in metrics] for direction in ['fixed_to_moving','moving_to_fixed'] ]] for k in pairs]]
for i,t in enumerate(r['trials']):
 name=f'benchmark_017_trial_{i+1}.json'
 head={k:v for k,v in t.items() if k!='records'}
 head['record_columns']=['row_index','time_s','tf_deg_mm','tibia_native_to_femur_fixed_world','pair_results']
 head['pair_order']=pairs;head['pair_result_columns']=['crossing_pairs','fixed_to_moving','moving_to_fixed'];head['distance_columns']=metrics
 s=json.dumps(head,separators=(',',':'))[:-1]+',"records":[\n'+',\n'.join(json.dumps(pack(x),separators=(',',':')) for x in t['records'])+'\n]}\n'
 # Verify all numeric data can be recovered without rounding.
 d=json.loads(s)
 for original,packed in zip(t['records'],d['records']):
  assert original['row_index']==packed[0] and original['tibia_native_to_femur_fixed_world']==packed[3]
  for k,values in zip(pairs,packed[4]):
   assert original['pairs'][k]['crossing_pairs']==values[0]
   for direction,measurements in zip(['fixed_to_moving','moving_to_fixed'],values[1:]):
    assert original['pairs'][k][direction]==dict(zip(metrics,measurements))
 (p/name).write_text(s)
 r['trials'][i]={k:v for k,v in t.items() if k not in ('records','sensitivity')}
 r['trials'][i]['detail_file']=name
(p/'benchmark_017_results.json').write_text(json.dumps(r,indent=2,allow_nan=False)+'\n')
