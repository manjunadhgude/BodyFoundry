"""Retrieve byte ranges from canonical REHAB24-6 ZIP and verify each entry CRC.
Research only: upstream CC BY-NC 4.0 plus described research-use restriction.
Usage: python download_rehab24_subset.py OUTPUT_DIR EXERCISE_NUMBER
"""
import concurrent.futures, io, pathlib, struct, sys, zipfile, zlib
import urllib.request
url='https://zenodo.org/api/records/13305826/files/3d_joints.zip/content'
out=pathlib.Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=True)
exercise=int(sys.argv[2])
def get_range(start,end):
    r=urllib.request.urlopen(urllib.request.Request(url,headers={"Range":f"bytes={start}-{end}"}),timeout=90)
    data=r.read()
    assert r.status==206 and len(data)==end-start+1 and r.headers['Content-Range'].startswith(f'bytes {start}-{end}/'), (r.status,r.headers)
    return data
tail=get_range(551233441,551298976)
i=tail.rfind(b'PK\x05\x06'); assert i>=0
_,_,_,_,count,cdsize,cdoffset,_=struct.unpack_from('<4s4H2IH',tail,i)
assert count==136 and cdoffset+cdsize==551298955
p=cdoffset-551233441; entries=[]
for _ in range(count):
    h=struct.unpack_from('<4s6H3I5H2I',tail,p)
    assert h[0]==b'PK\x01\x02'
    crc,cs,us,fn,ex,cm,off=h[7],h[8],h[9],h[10],h[11],h[12],h[-1]
    name=tail[p+46:p+46+fn].decode()
    if name.startswith(f'Ex{exercise}/') and name.endswith('-30fps.npy'):
        entries.append((name,off,crc,cs,us))
    p+=46+fn+ex+cm
def fetch(entry):
    name,off,crc,cs,us=entry
    data=get_range(off, min(off+cs+4095,551285109))
    h=struct.unpack_from('<4s5H3I2H',data)
    assert h[0]==b'PK\x03\x04' and h[3]==8 and h[6:9]==(crc,cs,us)
    start=30+h[-2]+h[-1]
    assert data[30:30+h[-2]].decode()==name
    raw=zlib.decompress(data[start:start+cs],-15)
    assert len(raw)==us and zlib.crc32(raw)==crc
    path=out/pathlib.Path(name).name; path.write_bytes(raw)
    print(name, len(raw), 'CRC verified',flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    list(ex.map(fetch,entries))
print('verified',len(entries),'entries')
