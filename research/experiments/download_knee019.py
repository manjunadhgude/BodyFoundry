"""Recover MRI-LKA cartilage FE inputs via CRC-verified ZIP ranges.
Usage: python download_knee019.py KNEE016 KNEE019 [--cached]
"""
import pathlib,sys,struct,zlib,hashlib,json,urllib.request
root,out=map(pathlib.Path,sys.argv[1:3]);out.mkdir(exist_ok=True);cached='--cached' in sys.argv
ranges=[(58297236,59122073,'femur'),(59854865,63465677,'tibia'),(63465678,67076390,'tibia2'),(67586171,68309651,'surfaces'),(68344396,68357798,'props'),(68488279,68490315,'main')]
b=(root/'models-central.bin').read_bytes();e=b.rfind(b'PK\x05\x06');_,_,_,_,count,cs,off,_=struct.unpack_from('<4s4H2IH',b,e);assert off==83441637
entries=[];p=0
for _ in range(count):
 h=struct.unpack_from('<4s6H3I5H2I',b,p);assert h[0]==b'PK\x01\x02'
 n=b[p+46:p+46+h[10]].decode();p+=46+h[10]+h[11]+h[12]
 if n.startswith('Working Models/MRI-LKA/Abaqus Input Files/') and len(n.split('/'))==4 and n.endswith('.inp'):
  entries.append((n,h))
wanted={'CART1-FEMUR-S192803L_2.inp','CART2-TIBIA-S192803L.inp','CART2-TIBIA-S192803L_2.inp','CART-ART-SURFACE.inp','CART-FEMUR-TIBIA-ART-SURF.inp','CART-BONE-NODES.inp','CONTACT-TF.inp','CONTACT-INCLUSIONS-PFTF.inp','PROPS-CART.inp','OUTPUTS-CONTACT.inp','S192803_MAIN_LAXITY_Passive_Flex.inp','MAIN_S192803_Lax_v1.inp'}
manifest=[]
for a,b,name in ranges:
 path=out/(name+'.bin')
 if not cached:
  req=urllib.request.Request('https://zenodo.org/records/10416664/files/Working_Models.zip?download=1',headers={'Range':f'bytes={a}-{b}'})
  with urllib.request.urlopen(req,timeout=180) as r:
   assert r.status==206 and r.headers['Content-Range']==f'bytes {a}-{b}/83569010';path.write_bytes(r.read())
 buf=path.read_bytes();assert len(buf)==b-a+1
 for n,h in entries:
  base=pathlib.Path(n).name
  if base not in wanted or not a<=h[-1]<=b:continue
  i=h[-1]-a;loc=struct.unpack_from('<4s5H3I2H',buf,i);assert loc[0]==b'PK\x03\x04';assert buf[i+30:i+30+loc[-2]].decode()==n
  start=i+30+loc[-2]+loc[-1];raw=zlib.decompress(buf[start:start+h[8]],-15)
  assert len(raw)==h[9] and zlib.crc32(raw)==h[7]
  (out/base).write_bytes(raw);manifest.append(dict(entry=n,crc32=f'{h[7]:08x}',sha256=hashlib.sha256(raw).hexdigest()))
assert set(pathlib.Path(e['entry']).name for e in manifest)==wanted
(out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
