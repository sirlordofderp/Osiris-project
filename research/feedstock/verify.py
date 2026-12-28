"""Reproduce the OSD-476 inventory from NASA ISA. Only fetch pinned public sources."""
import argparse, csv, hashlib, io, json, re, urllib.request, zipfile
from pathlib import Path

D = Path(__file__).resolve().parent
sources = json.loads((D/'sources.json').read_bytes())

def read(cache, key, download):
    meta = sources[key]
    p = cache/key
    if p.exists():
        data = p.read_bytes()
    elif download:
        with urllib.request.urlopen(meta['url'], timeout=60) as r:
            data = r.read(meta['bytes']+1)
    else:
        raise FileNotFoundError(p)
    if len(data) != meta['bytes'] or hashlib.sha256(data).hexdigest() != meta['sha256']:
        raise ValueError(f'{key} changed. Review before updating the source lock.')
    if not p.exists():
        p.write_bytes(data)
    return data

def replay(cache, download=False):
    cache.mkdir(exist_ok=True,parents=True)
    for key in sources:
        data = read(cache, key, download)
        if key=='isa':
            archive=zipfile.ZipFile(io.BytesIO(data))
    with (D/'materials.csv').open(encoding='utf-8-sig') as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==len(set(r['sample'] for r in rows))==11
    assert all(r['sheet'] in sources for r in rows)
    expected={r['mission']:r['sample'] for r in rows if r['OSD476']=='yes'}
    text=archive.read('i_Investigation.txt').decode()
    records=re.findall(r'Apollo (\d+) \((\d{5})—([\d, ]+)\)',text)
    assert len(records)==3 and {m:k for m,k,_ in records}==expected
    samples=list(csv.DictReader(io.StringIO(archive.read('s_OSD-476.txt').decode()),delimiter='\t'))
    assert len(samples)==20
    ids={r['Sample Name']:r['Factor Value[Treatment]'] for r in samples}
    assert len(ids)==20
    out=io.StringIO()
    writer=csv.writer(out,lineterminator='\n')
    writer.writerow(['mission','material','listed_splits','ISA_treatment_rows','sample_to_split_key'])
    for m,k,group in records:
        splits=[s.strip() for s in group.split(',')]
        n=sum(v==f'Apollo {m} regolith' for v in ids.values())
        assert len(set(splits))==len(splits)==n==4
        writer.writerow([m,k,' '.join(splits),n,'unresolved'])
    assert sum('JSC-1A' in v for v in ids.values())==8
    return out.getvalue()

if __name__=='__main__':
    if not __debug__: raise SystemExit('Enable assertions')
    p=argparse.ArgumentParser()
    p.add_argument('cache',type=Path)
    p.add_argument('--download',action='store_true')
    p.add_argument('--write',action='store_true')
    a=p.parse_args()
    result=replay(a.cache,a.download)
    path=D/'allocations.csv'
    if a.write: path.write_bytes(result.encode())
    assert path.read_text()==result
    print('PASS: 19 source hashes, 11 materials, 12 splits, 20 ISA rows')
