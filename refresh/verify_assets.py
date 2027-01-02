from pathlib import Path
expected={name:'sha256:'+digest for digest,name in (line.split('  ',1) for line in Path('checks.txt').read_text().splitlines()) if name!='windows-update.xml'}
actual={name:digest for digest,name in (line.split() for line in Path('../release-list').read_text().splitlines())}
assert len(expected)==43 and actual==expected, 'Published assets differ from the signed release'
