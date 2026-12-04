"""CRC-verified aligned CT data for S192803. Requires 015 central-directory range.
Usage: python download_knee016.py KNEE015 KNEE016 [--cached]
"""
import sys,pathlib,struct,zlib,hashlib,json,urllib.request
src,out=map(pathlib.Path,sys.argv[1:3]);out.mkdir(exist_ok=True);cached='--cached' in sys.argv
ranges={'Femur':(56,10518858,'femur'),'Patella':(21172502,21844677,'patella'),'TibFib':(22520981,32649010,'tibfib')}
tail=(src/'mri-range.bin').read_bytes()
base=119064237
p=tail.rfind(b'PK\x05\x06')
_,_,_,_,count,cs,off,_=struct.unpack_from('<4s4H2IH',tail,p)
p=off-base;assert p>=0
manifest=[]
for _ in range(count):
 h=struct.unpack_from('<4s6H3I5H2I',tail,p);assert h[0]==b'PK\x01\x02'
 n=tail[p+46:p+46+h[10]].decode();p+=46+h[10]+h[11]+h[12]
 if 'Aligned CT Scan STLs' not in n or 'Left_aligned.stl' not in n:continue
 k=pathlib.Path(n).name.split('_')[1];a,b,s=ranges[k];assert h[-1]==a
 path=out/(s+'.bin')
 if not cached:
  req=urllib.request.Request('https://zenodo.org/records/10521352/files/STLs.zip?download=1',headers={'Range':f'bytes={a}-{b}'})
  with urllib.request.urlopen(req,timeout=180) as r:
   assert r.status==206 and r.headers['Content-Range'].startswith(f'bytes {a}-{b}/');path.write_bytes(r.read())
 buf=path.read_bytes();assert len(buf)==b-a+1
 loc=struct.unpack_from('<4s5H3I2H',buf,0);assert loc[0]==b'PK\x03\x04'
 assert buf[30:30+loc[-2]].decode()==n
 start=30+loc[-2]+loc[-1];raw=zlib.decompress(buf[start:start+h[8]],-15)
 assert len(raw)==h[9] and zlib.crc32(raw)==h[7]
 (out/pathlib.Path(n).name).write_bytes(raw)
 manifest.append(dict(bone=k,entry=n,crc32=f'{h[7]:08x}',sha256=hashlib.sha256(raw).hexdigest()))
assert len(manifest)==3
(out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
# Recover source FE model and original convention code from companion publication repository.
def model_range(a,b,name):
 p=out/name
 if not cached:
  req=urllib.request.Request('https://zenodo.org/records/10416664/files/Working_Models.zip?download=1',headers={'Range':f'bytes={a}-{b}'})
  with urllib.request.urlopen(req,timeout=180) as r:
   assert r.status==206 and r.headers['Content-Range']==f'bytes {a}-{b}/83569010'
   p.write_bytes(r.read())
 data=p.read_bytes();assert len(data)==b-a+1
 return data
tail=model_range(83441637,83569009,'models-central.bin')
bones=model_range(55895731,57491985,'model-bones.bin')
axes=model_range(68335891,68337734,'model-axes.bin')
p=tail.rfind(b'PK\x05\x06')
_,_,_,_,count,cs,off,_=struct.unpack_from('<4s4H2IH',tail,p);assert off==83441637
p=0;model_manifest=[]
wanted={'BONE1-FEMUR-S192803L.inp','BONE2-TIBFIB-S192803L.inp','BONE3-PATELLA-S192803L.inp','GS_KIN_AXES.inp','GS_NODES.inp'}
for _ in range(count):
 h=struct.unpack_from('<4s6H3I5H2I',tail,p);assert h[0]==b'PK\x01\x02'
 n=tail[p+46:p+46+h[10]].decode();p+=46+h[10]+h[11]+h[12]
 name=pathlib.Path(n).name
 if not n.startswith('Working Models/MRI-LKA/Abaqus Input Files/') or name not in wanted:continue
 buf,base=(bones,55895731) if name.startswith('BONE') else (axes,68335891)
 i=h[-1]-base;assert i>=0
 loc=struct.unpack_from('<4s5H3I2H',buf,i);assert loc[0]==b'PK\x03\x04'
 assert buf[i+30:i+30+loc[-2]].decode()==n
 start=i+30+loc[-2]+loc[-1];raw=zlib.decompress(buf[start:start+h[8]],-15)
 assert len(raw)==h[9] and zlib.crc32(raw)==h[7]
 (out/name).write_bytes(raw)
 model_manifest.append(dict(entry=n,crc32=f'{h[7]:08x}',sha256=hashlib.sha256(raw).hexdigest()))
assert len(model_manifest)==5
(out/'model_manifest.json').write_text(json.dumps(model_manifest,indent=2)+'\n')
p=out/'processing.zip'
if not cached:
 with urllib.request.urlopen('https://zenodo.org/records/10416664/files/Processing_Code.zip?download=1',timeout=180) as r:p.write_bytes(r.read())
assert hashlib.md5(p.read_bytes()).hexdigest()=='beec496b25f0d8f9b622a2381ae2b4e9'
