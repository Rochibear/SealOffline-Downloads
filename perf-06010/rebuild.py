import json,sys,zipfile
def rebuild(recipe, base, write):
    with zipfile.ZipFile(recipe) as kit:
        literal=kit.read('changed.bin')
        for changed,offset,size in json.loads(kit.read('map.json')):
            if changed:
                write(literal[offset:offset+size])
            else:
                base.seek(offset)
                write(base.read(size))
if __name__=='__main__':
    with open('../original.zip','rb') as base,open(sys.argv[1],'wb') as out:
        rebuild('changes.zip',base,out.write)
