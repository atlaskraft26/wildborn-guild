#!/usr/bin/env python3
import argparse,json,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=Path('assembled'));a=p.parse_args()
root=Path(__file__).resolve().parent; d=json.loads((root/'manifest.json').read_text())
a.output.mkdir(parents=True,exist_ok=True)
for e in d['files']:
 out=a.output/e['name'];tmp=out.with_suffix(out.suffix+'.tmp')
 with tmp.open('wb') as f:
  for part in e['parts']:
   b=(root/part['path']).read_bytes()
   assert len(b)==part['bytes'] and hashlib.sha256(b).hexdigest()==part['sha256'],part['path']
   f.write(b)
 assert tmp.stat().st_size==e['bytes'] and hashlib.sha256(tmp.read_bytes()).hexdigest()==e['sha256'],e['name']
 tmp.replace(out)
 print('VERIFIED',e['name'])
