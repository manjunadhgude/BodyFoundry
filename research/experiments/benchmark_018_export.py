"""Separate audit summary and frame-level JSON, retaining full numerical precision."""
import sys,json,pathlib
p=pathlib.Path(sys.argv[2]);p.mkdir(exist_ok=True)
j=json.loads(pathlib.Path(sys.argv[1]).read_text());frames=j.pop('frame_results')
name='benchmark_018_frames.json'
s='[\n'+',\n'.join(json.dumps(x,separators=(',',':')) for x in frames)+'\n]\n'
assert json.loads(s)==frames
(p/name).write_text(s);j['frame_results_file']=name
(p/'benchmark_018_results.json').write_text(json.dumps(j,indent=2,allow_nan=False)+'\n')
