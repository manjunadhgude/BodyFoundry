"""Split batch report into compact reproducible files with no rounding."""
import sys,pathlib,json
p=pathlib.Path(sys.argv[2]);p.mkdir(exist_ok=True)
j=json.loads(pathlib.Path(sys.argv[1]).read_text());r=j.pop('results')
assert len(r)==120 and len({x['id'] for x in r})==120
files=[]
for i in range(0,120,30):
 n=f'batch_001_120_cases_{i+1:03d}_{i+30:03d}.json'
 data='[\n'+',\n'.join(json.dumps(x,separators=(',',':'),allow_nan=False) for x in r[i:i+30])+'\n]\n'
 assert json.loads(data)==r[i:i+30];(p/n).write_text(data);files.append(n)
j['case_files']=files
(p/'batch_001_120_results.json').write_text(json.dumps(j,indent=2,allow_nan=False)+'\n')
