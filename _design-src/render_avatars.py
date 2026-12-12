from PIL import Image, ImageFilter, ImageDraw
import numpy as np, sys
W,H=642,620; S=4
def layers(kind):
    deep=Image.new('L',(W*S,H*S),0); light=Image.new('L',(W*S,H*S),0)
    dd=ImageDraw.Draw(deep); dl=ImageDraw.Draw(light); sc=lambda b:[x*S for x in b]
    def op(a,c,shape,box,**kw):
        k=dict(kw)
        if 'radius' in k: k['radius']*=S
        getattr(a,shape)(sc(box),fill=255,**k); getattr(c,shape)(sc(box),fill=0,**k)
    L=lambda sh,b,**k: op(dl,dd,sh,b,**k); D=lambda sh,b,**k: op(dd,dl,sh,b,**k)
    if kind=='m':
        L('ellipse',(84,372,558,820)); L('rounded_rectangle',(276,300,366,410),radius=26)
        D('ellipse',(212,92,430,300)); D('rounded_rectangle',(212,170,250,262),radius=18); D('rounded_rectangle',(392,170,430,262),radius=18)
        L('ellipse',(204,212,240,286)); L('ellipse',(402,212,438,286)); L('ellipse',(234,146,408,350))
        D('polygon',(262,396,321,450,300,478,240,414)); D('polygon',(380,396,321,450,342,478,402,414))
    else:
        L('ellipse',(84,392,558,830)); D('ellipse',(196,86,446,380)); D('ellipse',(176,280,466,480)); L('ellipse',(250,150,392,344))
    return deep.resize((W,H),Image.LANCZOS), light.resize((W,H),Image.LANCZOS)
def shift_down(a,n):
    out=np.zeros_like(a); out[n:]=a[:-n]; return out
def render(kind,out,tileA,tileB,blobA,blobB,deepA,deepB,blob):
    deep,light=layers(kind)
    dm=np.asarray(deep).astype(float)/255; lm=np.asarray(light).astype(float)/255
    mk=np.clip(dm+lm,0,1); mask=Image.fromarray((mk*255).astype(np.uint8))
    yy=np.linspace(0,1,H)[:,None,None]; xx=np.linspace(0,1,W)[None,:,None]
    g=yy*0.65+xx*0.35; bg=np.array(tileA,float)*(1-g)+np.array(tileB,float)*g
    b=Image.new('L',(W,H),0); ImageDraw.Draw(b).ellipse((blob[0]-blob[2],blob[1]-blob[2],blob[0]+blob[2],blob[1]+blob[2]),fill=255); b=b.filter(ImageFilter.GaussianBlur(5))
    bm=np.asarray(b).astype(float)[...,None]/255
    scene=bg*(1-bm)+(np.array(blobA,float)*(1-yy)+np.array(blobB,float)*yy)*bm
    sh=shift_down(np.asarray(mask.filter(ImageFilter.GaussianBlur(16))).astype(float)/255,12)[...,None]*0.16
    scene=scene*(1-sh)+np.array([40,50,110],float)*sh
    frost=np.asarray(Image.fromarray(np.clip(scene,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(24))).astype(float)*0.40+255*0.60
    dcol=np.array(deepA,float)*(1-yy)+np.array(deepB,float)*yy
    deepglass=dcol*0.80+frost*0.20
    if kind=='m':
        colmask=np.zeros((H,W)); colmask[380:500,:]=1
        deepglass=deepglass*(1-colmask[...,None]*0.7)+frost*colmask[...,None]*0.7
    outp=scene*(1-lm[...,None]*0.94)+frost*lm[...,None]*0.94
    outp=outp*(1-dm[...,None]*0.95)+deepglass*dm[...,None]*0.95
    edge=np.asarray(mask.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(1.1))).astype(float)/255
    up=np.zeros_like(edge); up[3:,3:]=edge[:-3,:-3]
    hl=np.clip(edge-up,0,1)[...,None]*0.9
    outp=outp*(1-hl)+255*hl
    Image.fromarray(np.clip(outp,0,255).astype(np.uint8)).save(out,'WEBP',quality=90,method=6)
D='/home/claude/shura-demo/assets/img/'
render('m',D+'therapist-brother.webp',(244,246,255),(228,233,255),(150,175,255),(70,98,232),(98,128,255),(40,70,200),(470,400,150))
render('f',D+'therapist-sister.webp',(255,246,249),(252,232,240),(255,190,208),(222,96,140),(236,108,150),(168,52,96),(470,400,150))
