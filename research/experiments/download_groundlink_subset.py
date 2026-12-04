"""Fetch only squat/walk/ballet-small-jump C3D trials from GroundLink subject s001.
Checks ZIP CRC and byte-range headers. No raw data redistribution.
Usage: python download_groundlink_subset.py OUTPUT_DIR
"""
import concurrent.futures,pathlib,struct,sys,zlib,urllib.request
out=pathlib.Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
urls={kind:f'https://csr.bu.edu/groundlink/groundlink_data/{kind}/s001_{kind}.zip' for kind in ['c3d']}
sizes={'c3d':454215794,'force':7761655}
def get(url,start,end):
    with urllib.request.urlopen(urllib.request.Request(url,headers={'Range':f'bytes={start}-{end}'}),timeout=90) as r:
        b=r.read();assert r.status==206 and len(b)==end-start+1 and r.headers['Content-Range'].startswith(f'bytes {start}-{end}/')
    return b
def list_entries(kind):
    size=sizes[kind];base=size-65536;tail=get(urls[kind],base,size-1)
    i=tail.rfind(b'PK\x05\x06');assert i>=0
    _,_,_,_,count,cs,off,_=struct.unpack_from('<4s4H2IH',tail,i)
    assert off+cs==base+i
    p=off-base; entries=[]
    for _ in range(count):
        h=struct.unpack_from('<4s6H3I5H2I',tail,p);assert h[0]==b'PK\x01\x02'
        crc,cs,us,fn,ex,cm,off=h[7],h[8],h[9],h[10],h[11],h[12],h[-1]
        name=tail[p+46:p+46+fn].decode()
        if any(f'_{task}_{trial}.' in name for task,trials in [('squat',[2,3,4]),('walk',[1,2,3]),('balletsmalljump',[2,3,4])] for trial in trials):
            entries.append((kind,name,off,crc,cs,us))
        p+=46+fn+ex+cm
    assert len(entries)==9
    return entries
def fetch(entry):
    kind,name,off,crc,cs,us=entry
    path=out/pathlib.Path(name).name
    if path.exists() and path.stat().st_size==us and zlib.crc32(path.read_bytes())==crc:
        print(name,'already CRC verified',flush=True);return
    data=get(urls[kind],off,off+cs+4095)
    h=struct.unpack_from('<4s5H3I2H',data);assert h[0]==b'PK\x03\x04'
    start=30+h[-2]+h[-1];assert data[30:30+h[-2]].decode()==name
    raw=zlib.decompress(data[start:start+cs],-15) if h[3]==8 else data[start:start+cs]
    assert len(raw)==us and zlib.crc32(raw)==crc
    (out/pathlib.Path(name).name).write_bytes(raw)
    print(name,len(raw),'CRC verified',flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
    entries=list(pool.map(list_entries,urls))
    list(pool.map(fetch,[e for group in entries for e in group]))
