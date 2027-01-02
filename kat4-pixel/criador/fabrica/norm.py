from sep import *
W,H=115,146
def recorta(n,x0,y0,x1,y1):
    a,l,r=C(n);i=[q for q in r if q[:4]==(x0,y0,x1,y1)][0];q=a[y0:y1,x0:x1].copy();q[...,3]=np.where(ndi.binary_dilation(l[y0:y1,x0:x1]==i[5],np.ones((3,3)))&(q[...,3]>0),255,0);return q
_c={}
def C(n):
    if n not in _c:_c[n]=sprites(n)
    return _c[n]
def limpa_verde(q):
    """tira a contaminação verde da borda"""
    a=q.astype(int);R,G,B=a[...,0],a[...,1],a[...,2];m=(G>np.maximum(R,B)*1.18)&(G-np.maximum(R,B)>14)&(a[...,3]>0)
    borda=m&ndi.binary_dilation(a[...,3]==0,np.ones((3,3)),iterations=4)
    return borda
def reduz(q,s,verde_ok=False):
    """redução por maioria: cada pixel novo recebe a cor mais comum do seu quadrado (mantém o traço de pixel art)"""
    h,w=q.shape[:2];nw,nh=int(round(w*s)),int(round(h*s));o=np.zeros((nh,nw,4),np.uint8);k=1/s
    al=q[...,3]>0;bv=limpa_verde(q)
    if not verde_ok: al=al&~bv
    lum=q[...,:3].astype(int).sum(-1)
    for y in range(nh):
        y0,y1=int(y*k),max(int(y*k)+1,int((y+1)*k))
        for x in range(nw):
            x0,x1=int(x*k),max(int(x*k)+1,int((x+1)*k));m=al[y0:y1,x0:x1];T=(q[y0:y1,x0:x1,3]>0)
            if T.mean()<.5 or not m.any(): continue
            p=q[y0:y1,x0:x1,:3][m].astype(int);b=(p//24);key=b[:,0]*10000+b[:,1]*100+b[:,2];u,i,c=np.unique(key,return_inverse=True,return_counts=True)
            # o traço escuro ganha empate, pra linha não sumir
            pe=c.astype(float);pe+=np.array([(.25*len(p) if p[i==j].sum(1).mean()<110 else 0) for j in range(len(u))]);o[y,x,:3]=np.median(p[i==pe.argmax()],0);o[y,x,3]=255
    return o
def poe(q,cx=57,pe=143):
    o=np.zeros((H,W,4),np.uint8);h,w=q.shape[:2];x=int(round(cx-w/2));y=pe-h+1
    for j in range(h):
        for i in range(w):
            if q[j,i,3] and 0<=y+j<H and 0<=x+i<W:o[y+j,x+i]=q[j,i]
    return o
S_CORPO=80/287.;S_ROUPA=76/237.
def ordem(n): # lista na ordem de leitura (5 colunas x 4 linhas)
    r=C(n)[2];r=sorted(r,key=lambda q:q[3]);o=[]
    for i in range(0,20,5):o+=sorted(r[i:i+5],key=lambda q:q[0])
    return [q[:4] for q in o]
