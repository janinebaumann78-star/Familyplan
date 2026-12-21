import pathlib, shutil, struct, zlib
root=pathlib.Path(__file__).resolve().parent
out=root/'public'
out.mkdir(exist_ok=True)
for f in ('index.html','manifest.webmanifest','sw.js'):
    shutil.copyfile(root/f,out/f)
def chunk(kind,data):
    return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data)&0xffffffff)
def icon(n,name):
    bg=(0,105,217); white=(255,255,255)
    colors=[(38,113,200),(191,81,128),(38,134,94),(168,107,18)]
    def pixel(x,y):
        u=(x+.5)/n;v=(y+.5)/n
        if .19<=u<=.81 and .24<=v<=.79:
            if .35<=v<=.39:return bg
            if .43<=v<=.72:
                for i,c in enumerate(colors):
                    cx=.30+i*.133
                    for cy in (.49,.63):
                        if (u-cx)**2+(v-cy)**2<.036**2:return c
            return white
        if .20<=v<.29 and (.31<=u<=.36 or .64<=u<=.69):return white
        return bg
    raw=b''.join(b'\x00'+bytes(c for x in range(n) for c in pixel(x,y)) for y in range(n))
    png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',n,n,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b'')
    (out/name).write_bytes(png)
for n,name in ((192,'icon-192.png'),(512,'icon-512.png'),(180,'apple-touch-icon.png')):
    icon(n,name)
