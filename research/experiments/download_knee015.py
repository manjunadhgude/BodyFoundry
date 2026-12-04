"""Fetch matching S192803 geometry and filtered passive flexion via public Zenodo ZIP ranges.
Source DOI 10.5061/dryad.zkh1893gw; mirror https://zenodo.org/records/10521352.
Usage: python download_knee015.py OUTPUT_DIRECTORY [--cached]
Cached mode expects mri-range.bin and pflex-range.bin (exact ranges below) and dynamics-tail.bin.
No raw data redistribution.
"""
import sys,pathlib,urllib.request,struct,zlib,hashlib,json
out=pathlib.Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True);cached='--cached' in sys.argv
base='https://zenodo.org/records/10521352/files/'
def get(name,start,end,dest):
    p=out/dest
    if cached and p.exists():
        b=p.read_bytes();assert len(b)==end-start+1,(p,len(b));return b
    with urllib.request.urlopen(urllib.request.Request(base+name+'?download=1',headers={'Range':f'bytes={start}-{end}'}),timeout=120) as r:
        assert r.status==206 and r.headers['Content-Range'].startswith(f'bytes {start}-{end}/')
        b=r.read();assert len(b)==end-start+1;p.write_bytes(b);return b
def entries(tail,baseoff):
    pos=tail.rfind(b'PK\x05\x06');assert pos>=0
    _,_,_,_,count,cs,off,_=struct.unpack_from('<4s4H2IH',tail,pos)
    p=off-baseoff;assert p>=0 and off+cs==baseoff+pos
    for _ in range(count):
        h=struct.unpack_from('<4s6H3I5H2I',tail,p);assert h[0]==b'PK\x01\x02'
        n=tail[p+46:p+46+h[10]].decode();p+=46+h[10]+h[11]+h[12]
        yield n,h[7],h[8],h[9],h[-1],h[4]
def extract(buf,baseoff,entry):
    n,crc,cs,us,offset,method=entry
    i=offset-baseoff;assert i>=0
    h=struct.unpack_from('<4s5H3I2H',buf,i);assert h[0]==b'PK\x03\x04' and h[3]==method
    assert buf[i+30:i+30+h[-2]].decode()==n
    start=i+30+h[-2]+h[-1];packed=buf[start:start+cs];assert len(packed)==cs
    raw=zlib.decompress(packed,-15) if method==8 else packed
    assert len(raw)==us and zlib.crc32(raw)==crc,n
    p=out/pathlib.Path(n).name;p.write_bytes(raw)
    return {'archive_entry':n,'bytes':us,'crc32':f'{crc:08x}','sha256':hashlib.sha256(raw).hexdigest()}
tail=get('Dynamics_Data.zip',527873764,527939299,'dynamics-tail.bin')
pflex=get('Dynamics_Data.zip',196816634,202474599,'pflex-range.bin')
motion=[extract(pflex,196816634,e) for e in entries(tail,527873764) if '/RKS Data/Filtered/PFLEX/' in e[0] and e[0].endswith('.xlsx')]
assert len(motion)==2
mri=get('STLs.zip',119064237,141495697,'mri-range.bin')
geo=[extract(mri,119064237,e) for e in entries(mri,119064237) if '/Raw MRI Scan STLs/' in e[0] and e[0].endswith('.stl')]
assert len(geo)==12
manifest=dict(source='https://zenodo.org/records/10521352',specimen='S192803',geometry=geo,filtered_motion=motion,download_method='ZIP range; central-directory CRC32 verified for each extracted entry; no whole-archive MD5 assertion')
(out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('CRC verified',len(geo),'MRI meshes and',len(motion),'filtered experimental tables')
