import zipfile,json,hashlib,sys,io
from pathlib import Path
def make(source,recipe,output):
 with open(source,'rb') as base,zipfile.ZipFile(recipe) as z,open(output,'wb') as out:
  literal=z.read('delta.bin')
  for src,off,n in json.loads(z.read('map.json')):
   if src:out.write(literal[off:off+n])
   else:
    base.seek(off);out.write(base.read(n))
make('../base.zip',io.BytesIO(b''.join(p.read_bytes() for p in sorted(Path('segments').glob('part-*')))),sys.argv[1])
for f in sorted(Path('maps').glob('*.recipe')):make(sys.argv[1],f,f.stem)
