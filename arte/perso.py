# Personagens jogáveis da Noitada: recorta as folhas do ChatGPT (4 bustos em cima, 2 corpos inteiros embaixo, fundo magenta)
# e gera /home/claude/x1/perso_arte.json com os quadros em pixel art (bustos 4 quadros lado a lado, corpos 2 quadros).
import numpy as np, json, base64, io, sys
from PIL import Image
from corta import reduz
U='/mnt/user-data/uploads/'
FOLHAS={'tamandua':U+'ca98c631-image.png','onca':U+'cedc3ce1-image.png','lobo':U+'30f1b938-image.png',
        'arara':U+'89d78f9d-image.png','capivara':U+'80207e17-image.png'}
BW=72; CH=124          # largura do busto e altura do corpo, em pixels finais
def b64(im):
    b=io.BytesIO();im.save(b,'PNG',optimize=True);return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
def faixas(v,lim):
    out=[];ini=None
    for i,x in enumerate(v):
        if x>lim and ini is None:ini=i
        if x<=lim and ini is not None:
            if i-ini>25:out.append((ini,i))
            ini=None
    if ini is not None:out.append((ini,len(v)))
    return out
def limpa(m):   # tira pontinhos soltos (fundo que escapou) com um fechamento simples
    from scipy import ndimage
    lab,n=ndimage.label(~m);
    if n==0:return m
    tam=ndimage.sum(np.ones_like(lab),lab,range(1,n+1))
    fica=np.isin(lab,1+np.where(tam>=400)[0])
    return ~fica
def alinha(ref,m,maxd=60):   # deslocamento x que melhor encaixa a máscara m na ref (com peso na metade de baixo, o tronco)
    best=(1e18,0);h=ref.shape[0];peso=np.linspace(.3,1.5,h)[:,None]
    for d in range(-maxd,maxd+1,2):
        s=np.roll(m,d,1);c=((s^ref)*peso).sum()
        if c<best[0]:best=(c,d)
    return best[1]
def corta(nome,src):
    A=np.array(Image.open(src).convert('RGB')).astype(int)
    MAG=((A[:,:,0]-A[:,:,1])>80)&((A[:,:,2]-A[:,:,1])>80)
    MAG=limpa(MAG)
    H=A.shape[0];lin=(~MAG).sum(1)
    rows=faixas(lin,3)
    # linha dos bustos = primeira faixa; corpos = o resto até o fim
    r0=rows[0];r1=(rows[1][0],rows[-1][1])
    out={}
    for chave,(y0,y1),n in (('b',r0,4),('c',r1,2)):
        sub=~MAG[y0:y1];cols=faixas(sub.sum(0),2)
        cols=sorted(cols,key=lambda c:c[1]-c[0],reverse=True)[:n];cols.sort()
        assert len(cols)==n,(nome,chave,cols)
        W=max(b-a for a,b in cols)+40
        frames=[]
        for a,b in cols:
            cx=(a+b)//2;x0=cx-W//2
            r=np.zeros((y1-y0,W,3),int);m=np.ones((y1-y0,W),bool)
            xa=max(0,x0);xb=min(A.shape[1],x0+W)
            r[:,xa-x0:xb-x0]=A[y0:y1,xa:xb];m[:,xa-x0:xb-x0]=MAG[y0:y1,xa:xb]
            # só o que cai dentro da coluna (não puxa pedaço do vizinho)
            m[:, :max(0,a-x0-4)]=True;m[:,min(W,b-x0+4):]=True
            frames.append((r,m))
        # alinha todos ao primeiro (tronco/pernas parados)
        ref=~frames[0][1];al=[frames[0]]
        for r,m in frames[1:]:
            d=alinha(ref,~m);al.append((np.roll(r,d,1),np.roll(m,d,1)))
        # corta as bordas vazias comuns
        oc=np.zeros_like(ref)
        for r,m in al:oc|=~m
        ys=np.where(oc.any(1))[0];xs=np.where(oc.any(0))[0]
        ya,yb,xa,xb=ys[0],ys[-1]+1,max(0,xs[0]-4),min(W,xs[-1]+5)
        al=[(r[ya:yb,xa:xb],m[ya:yb,xa:xb]) for r,m in al]
        h,w=al[0][1].shape
        N=BW if chave=='b' else round(w*CH/h)
        red=[reduz(r,m,N) for r,m in al]
        from scipy import ndimage
        for f in red:   # tira lascas soltas (pedaço do quadro vizinho ou fundo que escapou)
            lab,nq=ndimage.label(f[:,:,3]>0)
            for q in range(1,nq+1):
                if (lab==q).sum()<25:f[lab==q]=0
        fh,fw=red[0].shape[:2]
        sh=np.zeros((fh,fw*n,4),np.uint8)
        for i,f in enumerate(red):sh[:,i*fw:(i+1)*fw]=f
        im=Image.fromarray(sh);im.save('perso/%s_%s.png'%(nome,chave))
        out[chave]={'src':b64(im),'w':fw,'h':fh}
    return out
import os;os.makedirs('perso',exist_ok=True)
J={k:corta(k,v) for k,v in FOLHAS.items()}
json.dump(J,open('/home/claude/x1/perso_arte.json','w'))
for k,v in J.items():print(k,v['b']['w'],v['b']['h'],v['c']['w'],v['c']['h'])
