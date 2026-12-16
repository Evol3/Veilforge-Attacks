def ray(img,cx,cy,a,r0,r1,w,ramp):
    pts=[(cx+r0*np.cos(a-w/r0*0.5) ,cy+r0*np.sin(a-w/r0*0.5)),(cx+r1*np.cos(a),cy+r1*np.sin(a)),(cx+r0*np.cos(a+w/r0*0.5),cy+r0*np.sin(a+w/r0*0.5))]
    # widen the base so short rays still read
    pts=[(cx+(r0)*np.cos(a)-w*np.sin(a),cy+r0*np.sin(a)+w*np.cos(a)),(cx+r1*np.cos(a),cy+r1*np.sin(a)),(cx+r0*np.cos(a)+w*np.sin(a),cy+r0*np.sin(a)-w*np.cos(a))]
    H,W=img.shape[:2]; m=poly_mask(H,W,pts); bevel(img,m,ramp)
def ring(img,cx,cy,r,w,ramp,sq=1.0,under=False):
    yy,xx=grid(*img.shape[:2]); f=ring_field(yy,xx,cx,cy,r,w,sq)
    n=len(ramp); thr=[0.05+i*0.9/n for i in range(n)]
    paint(img,f,ramp,thr=thr,mask=(img[...,3]==0) if under else None)
def disc(img,cx,cy,r,ramp,sq=1.0):
    yy,xx=grid(*img.shape[:2]); f=disc_field(yy,xx,cx,cy,r,sq)
    n=len(ramp); paint(img,f,ramp,thr=[0.02+i*0.85/n for i in range(n)])
def inward(img,cx,cy,n,r,ramp,rot=0,s=1):
    for k in range(n):
        a=rot+TAU*k/n
        if s: sparkle(img,cx+r*np.cos(a),cy+r*np.sin(a),s,ramp)
        else: px(img,cx+r*np.cos(a),cy+r*np.sin(a),ramp[-2])
def glitter(img,cx,cy,t0,t,n,rad,fall,ramp,seed):
    g=np.random.default_rng(seed)
    for k in range(n):
        a=g.uniform(0,TAU); r=g.uniform(0.5,1)*rad; ph=g.integers(0,3)
        age=t-t0
        x=cx+r*np.cos(a)*(1+0.08*age); y=cy+r*np.sin(a)*(1+0.08*age)+fall*age*age*0.5
        if not (3<=x<img.shape[1]-3 and 3<=y<img.shape[0]-3): continue
        if (age+ph)%3==0: sparkle(img,x,y,1,ramp)
        else: px(img,x,y,ramp[-2] if age<3 else ramp[-3])
def star5(img,cx,cy,r,rot,ramp):
    H,W=img.shape[:2]; bevel(img,poly_mask(H,W,star_pts(cx,cy,r,r*0.45,rot)),ramp)

