from arte import *
# linha, nome, id provisório que substitui, espelhar perfil?, base (px acima do queixo), escala
HT=[('Fedora',None,1,-29,.335),('Boné de patinha','bone',0,-27,.335),('Boné com estrela',None,1,-27,.335),
('Gorro preto',None,1,-27,.335),('Boina inglesa','boina',1,-29,.335),('Chapéu bucket',None,0,-27,.335),
('Gorro com pompom','gorro',1,-25,.31),('Gorro ushanka',None,1,-12,.335),('Chapéu de cowboy',None,1,-28,.345),
('Boné com óculos',None,1,-27,.335),('Chapéu de palha','palha',0,-30,.35),('Chapéu de bruxa',None,1,-26,.285),
('Boina branca',None,1,-30,.335),('Quepe de marinheiro',None,0,-27,.335),('Bandana',None,1,-26,.345),
('Cartola','cartola',1,-28,.315),('Chapéu de detetive',None,1,-27,.335),('Touca de aviador',None,1,-11,.335)]
def todos():
    r=C(10)[2];r=sorted(r,key=lambda q:q[3]);o=[]
    for i in range(0,54,9): o+=sorted(r[i:i+9],key=lambda q:q[0])
    return [q[:4] for q in o]
def chapeu(i):
    t=todos();n,_,esp_,base,s=HT[i];D={}
    for v,k in zip('fdc',range(3)):
        b=t[i*3+k];q=recorta(10,*b);verde=n in('Chapéu de detetive',);q=reduz(q,s,verde)
        if v=='d' and esp_:q=q[:,::-1]
        h,w=q.shape[:2];dx={'f':0,'c':0,'d':0}[v];o=np.zeros((H,W,4),np.uint8);x=int(round(57+dx-w/2));y=67+base-h+1+(2 if v=='c' else 0)
        for j in range(h):
            if 0<=y+j<H:
                for e in range(w):
                    if q[j,e,3] and 0<=x+e<W:o[y+j,x+e]=q[j,e]
        D[v]=o
    return D
@lru_cache(None)
def caudas():
    P=corpo_arte('atletico')['cauda_d'];q=recorta(4,1298,658,1491,982);q=assenta(reduz(q,80/q.shape[0]))
    lab,dk=separa(q,[(1,faixa([(55,72),(55,92)],5)|faixa([(50,108),(49,128)],2)|ret(57,134,66,140)),(8,ret(62,110,74,126)|ret(58,103,60,108))]);L=lab;c=pelagem(parte(q,lab,dk,8))[:,::-1];return P,c,(q,lab)
def cauda_arte(r,c):
    v=viste(r,c)
    if v=='e':return cauda_arte(2 if r<4 else r,c if r<4 else 2)[:,::-1]
    d,k,_=caudas();b=round(cos(2*passo(c))) if r<4 else 0;ang=(.10*sin(passo(c)) if r<4 else 0);s=r==5
    if v=='c': ys,xs=np.where(k[...,3]>0);rz=(xs[ys<ys.min()+4].mean(),ys.min()+1);return gira(k,rz,(57,99+b-(2 if s else 0)),ang-(0 if not s else .35))
    ys,xs=np.where(d[...,3]>0);rz=(xs.max()-1,ys[xs>xs.max()-3].min()+2);to=((50,104+b) if v=='f' else (55,102+b)) if not s else ((48,102) if v=='f' else (50,99))
    return gira(d,rz,to,ang+(0 if not s else -.25))
def posta_(d,r,c):
    from acess import posta
    v=viste(r,c);return posta(d['d' if v=='e' else v],r,c)
