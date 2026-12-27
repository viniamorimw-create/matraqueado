# monta o chão inteiro da sala (sem emenda e sem repetição visível) a partir das tábuas recortadas da folha do ChatGPT
import numpy as np, json, random
from PIL import Image
from scipy import ndimage as nd
src=open('/home/claude/kat4px_src/moveis/recortar.py').read().split('def mascara')[0]; G={}; exec(src,G); quant=G['quant']
OUT=G['OUT']; random.seed(7); rng=np.random.default_rng(7)
a=np.array(Image.open('/mnt/user-data/uploads/c5a278d2-image.png').convert('RGB'))
ai=a.astype(int); mag=(ai[...,0]>200)&(ai[...,2]>200)&(ai[...,1]<80)
lab,n=nd.label(~mag); sl=[s for s in nd.find_objects(lab) if (s[0].stop-s[0].start)>200]; sl.sort(key=lambda s:(s[0].start//200,s[1].start))
T=[a[s][5:-5,5:-5] for s in sl]   # tira a moldura escura de cada quadrado
K=13/58  # passo das tábuas: 58 px na folha -> 13 px no jogo (uma bota do Purim 1,5x)
SALA=(14*64,10*64); SW,SH=round(SALA[0]/K),round(SALA[1]/K)
lumf=lambda x:x.astype(int).sum(2)
def tabuas(t):
    L=lumf(t); lr=L.mean(1); esc=lr<lr.mean()*0.62
    lab,n=nd.label(~esc); faixas=[s[0] for s in nd.find_objects(lab) if s[0].stop-s[0].start>30]
    sep=t[faixas[0].stop:faixas[0].stop+5] if faixas[0].stop+5<len(t) else t[:5]
    pecas=[]
    for f in faixas:
        b=t[f]; lc=lumf(b[8:-8]).mean(0); j=lc<lc.mean()*0.6
        lb,m=nd.label(~j)
        for s in nd.find_objects(lb):
            if s[0].stop-s[0].start>40: pecas.append(b[:,s[0]])
    return pecas, sep
P=[tabuas(t) for t in T[:4]]
H0=int(np.median([p.shape[0] for ps,_ in P for p in ps])); SEP=P[0][1]; JUNTA=SEP[:, :4] if SEP.shape[1]>4 else SEP
fix=lambda p: np.array(Image.fromarray(p).resize((p.shape[1],H0),Image.NEAREST))
base,nos,gasta,mancha=[[fix(p) for p in ps if p.shape[1]>60] for ps,_ in P]
print('tábuas', len(base),len(nos),len(gasta),len(mancha),'altura',H0)
junta=np.array(Image.fromarray(SEP).resize((5,H0)))  # junta vertical: a mesma cor da linha entre fileiras
def chao(w,h,gasto=None):
    img=np.zeros((h,w,3),np.uint8); y=0; linha=SEP.shape[0]
    while y<h:
        x=-random.randint(0,400)
        while x<w:
            pool=random.choices([base,nos,mancha],[0.62,0.34,0.04])[0]
            if gasto is not None and gasto(x+200,y): pool=gasta
            p=pool[random.randrange(len(pool))]
            if random.random()<0.5: p=p[:,::-1]
            p=np.array(Image.fromarray(p).resize((int(p.shape[1]*random.uniform(1.8,2.6)),H0),Image.BICUBIC))  # tábua mais comprida (o veio só estica)
            cut=p[:, :random.randint(int(p.shape[1]*0.7),p.shape[1])]
            x0,x1=max(0,x),min(w,x+cut.shape[1]); hh=min(H0,h-y)
            if x1>x0: img[y:y+hh,x0:x1]=cut[:hh,x0-x:x1-x]
            x+=cut.shape[1]
            if 0<=x<w: img[y:y+hh,x:x+5]=junta[:hh,:min(5,w-x)]
            x+=5
        y+=H0
        if y<h: img[y:y+linha]=np.tile(SEP[:, :1],(1,w,1))[:min(linha,h-y)] if False else np.resize(SEP,(min(linha,h-y),w,3)) ; y+=linha
    return img
# caminho gasto: da porta (embaixo no meio) até a mesa e até o balcão
def gasto(x,y):
    cx=SW/2; return abs(x-cx)<380 and y>SH*0.55 and random.random()<0.55
F=chao(SW,SH,gasto)
def ajusta(x,br,sat):  # chão mais escuro e menos saturado que os personagens, pra eles destacarem
    f=x.astype(float); m=f.mean(2,keepdims=True); f=(m+(f-m)*sat)*br; return f.clip(0,255).astype(np.uint8)
F=ajusta(F,0.86,0.8)
# pedra atrás do balcão (faixa de cima) com a transição (tira de latão) da folha
ped=T[6]; tr=T[7]; TOPO=round(150/K)
pedra=np.zeros((TOPO,SW,3),np.uint8)
for yy in range(0,TOPO,ped.shape[0]):
    for xx in range(0,SW,ped.shape[1]): h=min(ped.shape[0],TOPO-yy); w=min(ped.shape[1],SW-xx); pedra[yy:yy+h,xx:xx+w]=ped[:h,:w]
F[:TOPO]=ajusta(pedra,0.85,0.6)
# tira de latão (linha clara da transição)
L=lumf(tr).mean(1); y0=int(np.argmax(L[len(L)//4:3*len(L)//4]))+len(L)//4; faixa=tr[y0-14:y0+14]
F[TOPO-14:TOPO+14]=np.resize(np.array(Image.fromarray(faixa).resize((ped.shape[1],28))),(28,SW,3)) if False else np.concatenate([faixa]*(SW//faixa.shape[1]+1),1)[:, :SW]
# tapete sob a mesa do centro (miolo com bordas da folha + franja nas pontas)
tap=T[4]; fr=T[5]; RW,RH=round(250/K),round(150/K)
miolo=np.array(Image.fromarray(tap).resize((RW,RH),Image.LANCZOS))
Lf=lumf(fr).mean(1); fim=int(np.argmax(np.diff((Lf<Lf[:40].mean()*0.8).astype(int))<0)) if False else 70
franja=np.array(Image.fromarray(fr[:fim]).resize((RW,round(fim*0.9)),Image.LANCZOS))
cx,cy=SW//2,round((SALA[1]/2+6)/K)
F[cy-RH//2:cy-RH//2+RH, cx-RW//2:cx-RW//2+RW]=miolo
F[cy-RH//2-franja.shape[0]:cy-RH//2, cx-RW//2:cx-RW//2+RW]=franja
F[cy-RH//2+RH:cy-RH//2+RH+franja.shape[0], cx-RW//2:cx-RW//2+RW]=franja[::-1]
im=Image.fromarray(F).resize(SALA,Image.BOX); q=np.array(im); q=quant(q).astype(np.uint8)
Image.fromarray(q).save(OUT+'chao_sala.png'); json.dump({'w':SALA[0],'h':SALA[1],'pedra_ate':150,'tapete':[SALA[0]//2,SALA[1]//2+6,250,150]},open(OUT+'chao.json','w'))
Image.fromarray(q).resize((SALA[0]*2,SALA[1]*2),Image.NEAREST).crop((0,0,1100,800)).save('/tmp/chao_zoom.png')
print('ok')
