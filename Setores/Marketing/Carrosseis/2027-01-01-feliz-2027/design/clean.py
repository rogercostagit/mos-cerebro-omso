from pathlib import Path
import struct
def clean(path):
    p=Path(path)
    data=p.read_bytes()
    pos=8
    out=data[:8]
    while pos<len(data):
        size=struct.unpack('>I',data[pos:pos+4])[0]+12
        if data[pos+4:pos+8] in (b'IHDR',b'IDAT',b'IEND',b'tRNS',b'PLTE'):
            out+=data[pos:pos+size]
        pos+=size
    p.write_bytes(out)
    from PIL import Image
    im=Image.open(p)
    assert not im.info
    im.verify()
if __name__=='__main__': clean('imagens/ano-novo.png')
