import hashlib,io,json,sys,zipfile
from pathlib import Path
base=Path('base.zip')
def digest(path):
 with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
assert digest(base)=='efa12380d1fbbcdd3426b193e999aa644211f226ed6408181b7e99344fdf7139'
with base.open('rb') as previous,zipfile.ZipFile('release-v041dev/transfer.zip') as z,Path('SealOffline-Origins-Windows-x64-V0.4.1.zip').open('wb') as out:
 literal=io.BytesIO(z.read('delta.bin'))
 for source,offset,count in json.loads(z.read('map.json')):
  f=literal if source else previous
  f.seek(offset);data=f.read(count);assert len(data)==count;out.write(data)
assert digest(Path('SealOffline-Origins-Windows-x64-V0.4.1.zip'))=='08e6f103dbdbea003ab12c62ac4c08075f7ada8830a23a5b5470ee5242b74300'
