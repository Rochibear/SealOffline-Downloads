import zipfile,json,hashlib,sys
from pathlib import Path
with open('../base.zip','rb') as base,zipfile.ZipFile('transfer.zip') as z,open(sys.argv[1],'wb') as out:
 literal=z.read('delta.bin')
 for src,off,n in json.loads(z.read('map.json')):
  if src:out.write(literal[off:off+n])
  else:
   base.seek(off);out.write(base.read(n))
