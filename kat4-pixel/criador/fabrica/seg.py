import numpy as np,heapq,sys
from scipy import ndimage as ndi
from PIL import Image
B='/home/claude/matraqueado/kat4-pixel/personagem/'
CH=['purim','guaxinim','jason','agata'];P={'purim':'modelo/purim','guaxinim':'guaxinim/guaxinim','jason':'jason/jason','agata':'agata/agata'}
W,H=115,146
HEAD,TORSO,LEGS,TAIL=1,2,3,4
def load(n): return np.array(Image.open(B+P[n]+'_spritesheet.png').convert('RGBA'))
def lum(c): return c[...,0]*.3+c[...,1]*.59+c[...,2]*.11
def view(r,c):
    if r==0:return 'f'
    if r==1:return 'c'
    if r==2:return 'd'
    if r==3:return 'e'
    return 'fcde'[c]
def segment(cell,v,sit,ch,r,k):
    op=cell[...,3]>0;rgb=cell[...,:3].astype(float);L=lum(rgb);dk=(L<32)&op
    if ch=='guaxinim': dk=(rgb.max(-1)<30)&op
    ys=np.where(op.any(1))[0];top=ys.min()
    hx=np.where(op[top:top+36].any(0))[0];cx=(hx.min()+hx.max())//2
    R=rgb[...,0];G=rgb[...,1];Bl=rgb[...,2]
    seed=np.zeros((H,W),int)
    sat=rgb.max(-1)-rgb.min(-1);yy,xx=np.mgrid[:H,:W]
    dx=xx-cx
    seed[:top+36]=HEAD
    bx=cx-4 if v=='d' else cx
    seed[top+56:top+66,bx-7:bx+8]=TORSO
    lim=-24 if ch=='agata' else -31
    seed[(yy>=132)&(dx>=(lim if v=='d' else -40))]=LEGS
    if not sit: seed[106:118,cx+(2 if v=='c' else -4):cx+10]=LEGS
    lx=np.where(op[92:128].any(0))[0].min()
    tr=ch=='jason' and v=='f' and not sit and k>=4 and r==0
    if not tr: seed[92:130,lx:lx+9]=TAIL
    else: seed[(dx>24)&(yy>104)&(yy<130)]=TAIL
    if v=='c': seed[(dx<-21)&(yy>104)&(yy<138)]=TAIL
    if v=='f' and not tr: seed[(dx<-27)&(yy>109)&(yy<138)]=TAIL
    if sit and v in 'fc':
        for x0 in (-19,12): seed[106:114,cx+x0:cx+x0+7]=LEGS
        if v=='c': seed[106:114,cx-19:cx-12]=TAIL
        if ch=='agata': seed[106:114,cx-19:cx+19]=0
    if sit and v=='d': seed[(yy>=118)&(dx>=0)]=LEGS; seed[(yy>=(118 if ch=='agata' else 110))&(dx<-12)]=TAIL; seed[104:112,cx+4:cx+14]=LEGS
    if v=='d' and not sit:
        seed[(yy>=118)&(yy<128)&(dx<-34)]=TAIL; seed[(yy>=(126 if ch=='agata' else 122))&(dx>lim)]=LEGS
        seed[(yy>88)&(yy<114)&(dx<-24)]=TAIL
    if r>=4 and v=='d' and not sit: seed[(yy>98)&(dx<-18)]=TAIL
    if sit and v=='c' and ch in('purim','guaxinim'): seed[(yy>106)&(dx<-12)]=TAIL
    def rng(y0,y1,x0,x1): return (yy>=y0)&(yy<y1)&(dx>=x0)&(dx<x1)
    if ch=='guaxinim':
        green=(G>R*1.02)&(G>Bl*1.25)&(L>35); seed[green&(yy>88)]=LEGS
        if v=='d': seed[rng(top+50,top+66,-16,8)&(sat>25)]=TORSO
        else: seed[rng(top+50,top+62,-17,18)&(sat>25)]=TORSO; seed[rng(top+56,top+64,-21,-16)&(sat>25)]=TORSO; seed[rng(top+60,top+72,19,25)&(sat>25)]=TORSO
        if v=='f' : seed[(dx<-27)&(yy>=84)&(sat>20)]=TAIL
        skin=(L>110)
        if v=='c':
            seed[rng(104,112,-14,-10)]=TAIL
            if r==4:
                for t in range(21): seed[102+int(t*1.3),cx-1-t]=TAIL
            elif not sit: seed[rng(97,100,-4,0)]=TAIL
            else: seed[rng(102,106,-8,-3)]=TAIL
    if ch=='jason':
        gray=(sat<22)&(L>42)&(L<140)&(yy>84)
        red=(R>G*2.2)&(R>70)&(yy>top+46)&(yy<108); seed[red]=TORSO
        cream=(L>150)&(yy>top+54)&(yy<104)&((np.abs(dx)>14)|(yy>top+58)); seed[cream]=TORSO
        brown=(sat>24)&(yy>104)&(R>45); seed[brown]=LEGS
        if v=='d':
            seed[gray&(dx>=-17)&(yy<114)]=TORSO; seed[gray&(dx<-22)]=TAIL
        elif v=='c':
            st=r>=4
            seed[gray&(dx>12)&(yy<116)]=TORSO
            seed[gray&(dx<6)&(yy>(108 if st else 98))&(yy<138)]=TAIL
            if st: seed[gray&(dx<-22)&(yy<(102 if sit else 101))]=TORSO
        else:
            seed[gray&(dx>=-19)&(dx<22)&(yy<(112 if sit else 106))]=TORSO
            if r==4: seed[gray&(dx>-28)&(dx<-19)&(yy<106)]=TORSO
            if tr: seed[gray&(dx<0)]=TORSO
            seed[gray&(dx>12)&(yy<(100 if tr else 114))]=TORSO
    if v=='f' and ch in('jason','guaxinim') and r==0:
        seed[(L>100)&(np.abs(dx)<=(22 if ch=='jason' else 16))&(yy<top+(48 if ch=='jason' else 47))]=HEAD
    if ch=='agata':
        red=(R>G*2.6)&(R>120)
        seed[red&(yy>94)]=LEGS; seed[red&(yy<84)&(yy>top+48)]=TORSO
        white=(L>185)&(sat<75)
        seed[white&(yy>82)&(yy<(104 if sit else 100 if (k==4 and r in(0,2)) else 114))]=TORSO
        arm=rng(78,92,-28,-15)|rng(78,92,14,28)
        if v=='d': arm=rng(80,94,-16,-4) if r!=3 else rng(82,90,-10,6)
        if not (v=='c' and r==1 and k==1): seed[arm&~red&op]=TORSO
        if v=='c':
            y0,x0,x1={1:(101,-15,0),4:(109,-20,4),5:(111,-22,4)}[r]
            seed[rng(y0,y0+3,x0,x1)&~red]=TAIL
            if r==1 and k==1: seed[rng(88,97,-25,-16)&~red&~white]=TAIL
        if v=='d': seed[rng(92,104,-34,-22)&~red]=TAIL
    if ch=='purim':
        cream=(L>170)&(yy>top+62)&(yy<108); seed[cream]=TORSO
        if sit and v=='c': seed[rng(98,126,-24,-12)]=TAIL;seed[rng(104,112,-12,-4)]=TAIL
    seed[~op]=0; seed[dk]=0
    if ch=='guaxinim':
        bl=(rgb.max(-1)<48)&(sat<16)&op
        th=ndi.binary_opening(bl,np.ones((3,3)))
        seed[th&(yy>top+48)&(yy<(112 if r==4 else 108))&(np.abs(dx)<36)]=TORSO
    D=np.full((H,W),1e9);lab=np.zeros((H,W),int);q=[]
    for y,x in zip(*np.where(seed>0)): D[y,x]=0;lab[y,x]=seed[y,x];q.append((0,y,x))
    heapq.heapify(q)
    while q:
        d,y,x=heapq.heappop(q)
        if d>D[y,x]:continue
        for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
            a,b=y+dy,x+dx
            if 0<=a<H and 0<=b<W and op[a,b]:
                nd=d+1+np.abs(rgb[a,b]-rgb[y,x]).sum()*.06+(28 if dk[a,b] else 0)
                if nd<D[a,b]: D[a,b]=nd;lab[a,b]=lab[y,x];heapq.heappush(q,(nd,a,b))
    # ilhas de contorno soltas
    for y,x in zip(*np.where(op&(lab==0))): lab[y,x]=HEAD if y<top+46 else TORSO
    return lab,dk
ORD={'f':[TAIL,LEGS,TORSO,HEAD],'d':[TAIL,LEGS,TORSO,HEAD],'c':[LEGS,TORSO,HEAD,TAIL]}
from scipy import ndimage as nd
def clean(l):
    for p in (1,2,3,4):
        m,n=nd.label(l==p,np.ones((3,3)))
        for i in range(1,n+1):
            c=m==i
            if c.sum()<45:
                e=l[nd.binary_dilation(c,np.ones((3,3)))&~c&(l>0)]
                if len(e): l[c]=np.bincount(e).argmax()
    return l
def outline(lab,dk,v):
    pr={p:i for i,p in enumerate(ORD[v])};out=lab.copy()
    for y,x in zip(*np.where(dk&(lab>0))):
        nb=lab[max(0,y-1):y+2,max(0,x-1):x+2];nd=dk[max(0,y-1):y+2,max(0,x-1):x+2]
        s=set(nb[(nb>0)&~nd])
        if s: out[y,x]=max(s,key=lambda p:pr[p])
    return out
def cells():
    for r in range(6):
        for c in range(8 if r<4 else 4): yield r,c
def segall(ch):
    a=load(ch);M=np.zeros(a.shape[:2],int)
    for r,c in cells():
        v=view(r,c);cell=a[r*H:r*H+H,c*W:c*W+W]
        if v=='e': cell=cell[:,::-1]
        l,dk=segment(cell,'d' if v=='e' else v,r==5,ch,r,c);l=clean(l);l=outline(l,dk,'d' if v=='e' else v);l=clean(l)
        if v=='e': l=l[:,::-1]
        M[r*H:r*H+H,c*W:c*W+W]=l
    return a,M
if __name__=='__main__':
    col=np.array([[90,110,120],[255,80,80],[80,160,255],[90,230,90],[255,220,40]])
    for ch in CH:
        a,M=segall(ch);np.save(ch+'.npy',M)
        o=a[...,:3]*.5+col[M]*.5;o[M==0]=col[0]
        Image.fromarray(o.astype('uint8')).resize((1840,1752),0).save(f'm_{ch}.png')
