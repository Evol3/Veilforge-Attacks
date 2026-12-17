import sys, numpy as np
from PIL import Image
sys.path.insert(0,'.')
from kits_basic import *
ids=sys.argv[2:]; out=sys.argv[1]
rows=[]
for cid in ids:
    cells=np.load('basic/%s.npy'%cid)
    bf=body_frames(cid)
    row=Image.new('RGB',(W*2*5,H*2),(20,18,28))
    for k,i in enumerate([1,2,3,4,5]):
        cv=Image.new('RGBA',(W*2,H*2),(20,18,28,255)); cv.alpha_composite(bf[FRAME_MAP[str(i)]],(OFF[0]*2,OFF[1]*2))
        cv.alpha_composite(Image.fromarray(cells[i],'RGBA').resize((W*2,H*2),Image.NEAREST)); row.paste(cv.convert('RGB'),(k*W*2,0))
    rows.append(row)
M=Image.new('RGB',(rows[0].width,H*2*len(rows)))
for r,im in enumerate(rows): M.paste(im,(0,r*H*2))
M=M.resize((int(M.width*0.55),int(M.height*0.55)),Image.LANCZOS); M.save(out)
