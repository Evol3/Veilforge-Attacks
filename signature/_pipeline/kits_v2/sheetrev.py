import sys,json
from PIL import Image, ImageDraw
out=sys.argv[1]; paths=sys.argv[2:]
rows=[]
for p in paths:
    m=json.load(open(p+'/meta.json')); S=Image.open(p+'/sheet.png').convert('RGBA')
    bg=Image.new('RGBA',S.size,(20,18,28,255)); bg.alpha_composite(S)
    sc=min(1.0,1500/bg.width, 170/bg.height); bg=bg.resize((int(bg.width*sc),int(bg.height*sc)),Image.NEAREST)
    rows.append((m['id']+' pk'+str(m['sync']['peak']),bg))
Wd=max(r[1].width for r in rows)+10; Ht=sum(r[1].height+14 for r in rows)
M=Image.new('RGB',(Wd,Ht),(40,38,50)); d=ImageDraw.Draw(M); y=0
for n,im in rows: d.text((2,y),n,fill=(255,255,0)); M.paste(im.convert('RGB'),(0,y+12)); y+=im.height+14
M.save(out)
