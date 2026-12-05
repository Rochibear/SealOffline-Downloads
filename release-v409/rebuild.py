import hashlib,io,json,sys,zipfile
from pathlib import Path
base=Path('base.zip')
def digest(path):
 with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
assert digest(base)=='d6d7e1bd8dd61f0155d101bf1e1e3649e786dfbbc2fe8136e294a92c768a1120'
with base.open('rb') as previous,zipfile.ZipFile('release-v409/transfer.zip') as z,Path('SealOffline-Origins-Windows-x64-V4.0.9.zip').open('wb') as out:
 literal=io.BytesIO(z.read('delta.bin'))
 for source,offset,count in json.loads(z.read('map.json')):
  f=literal if source else previous
  f.seek(offset);data=f.read(count);assert len(data)==count;out.write(data)
assert digest(Path('SealOffline-Origins-Windows-x64-V4.0.9.zip'))=='28ae409a99ac5b1401f9e455e0d5203cde30b294d743b39cc682619cf5837906'
