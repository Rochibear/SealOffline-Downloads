import hashlib,io,json,sys,zipfile
from pathlib import Path
base=Path('base.zip')
def digest(path):
 with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
assert digest(base)=='28ae409a99ac5b1401f9e455e0d5203cde30b294d743b39cc682619cf5837906'
with base.open('rb') as previous,zipfile.ZipFile('release-v410/transfer.zip') as z,Path('SealOffline-Origins-Windows-x64-V4.0.10.zip').open('wb') as out:
 literal=io.BytesIO(z.read('delta.bin'))
 for source,offset,count in json.loads(z.read('map.json')):
  f=literal if source else previous
  f.seek(offset);data=f.read(count);assert len(data)==count;out.write(data)
assert digest(Path('SealOffline-Origins-Windows-x64-V4.0.10.zip'))=='90443fcaea120087e2c19ba298a9ca9b81092ec1c0991f1c633f7df003a7a1c6'
