# recorta mesas, banquetas e chão das folhas do ChatGPT (fundo magenta), reduz para a escala do Purim 1,5x e puxa para a paleta mestra
import json, sys, runpy, numpy as np
from PIL import Image
from scipy import ndimage as nd
F=runpy.run_path('/home/claude/kat4px_src/objetos/fatias.py', run_name='lib') if False else None
src=open('/home/claude/kat4px_src/objetos/fatias.py').read().split('# ---------------- garrafa')[0]; G={}; exec(src,G)
G['RAMPAS']['madeira']=['#2a0f0d','#45180f','#5e2213','#7a2e17','#97401d','#b8592a','#d97a3a']  # madeira dos móveis (entra na paleta mestra)
PAL=np.array([G['hx'](c) for r in G['RAMPAS'].values() for c in r]); PL=G['oklab'](PAL.astype(float))
def quant(rgb): X=G['oklab'](rgb.astype(float)); d=((X[...,None,:]-PL)**2); d[...,0]*=1.3; return PAL[d.sum(-1).argmin(-1)]
U='/mnt/user-data/uploads/'; OUT='/home/claude/matraqueado/kat4-pixel/assets/moveis/'
import os; os.makedirs(OUT,exist_ok=True)
def mascara(a):
    r,g,b=[a[...,i].astype(int) for i in range(3)]
    fundo=(r>150)&(b>150)&(g<110)&(abs(r-b)<90)
    m=~fundo; m=nd.binary_opening(m,iterations=1); return nd.binary_erosion(m,iterations=2)
def pecas(path):
    a=np.array(Image.open(path).convert('RGB')); m=mascara(a)
    lab,n=nd.label(nd.binary_dilation(m,iterations=4)); sl=nd.find_objects(lab); out=[]
    for i,s in enumerate(sl):
        if (s[0].stop-s[0].start)*(s[1].stop-s[1].start)<4000: continue
        mm=m[s]&(lab[s]==i+1); rgba=np.dstack([a[s],(mm*255).astype(np.uint8)]); out.append((s[1].start,rgba))
    out.sort(key=lambda t:t[0]); return [r for _,r in out]
def reduz(rgba,k):
    im=Image.fromarray(rgba,'RGBA'); w,h=max(1,round(im.width*k)),max(1,round(im.height*k))
    # pré-multiplica pra borda não puxar magenta
    a=np.array(im).astype(float); a[...,:3]*=a[...,3:]/255; p=Image.fromarray(a.clip(0,255).astype(np.uint8),'RGBA').resize((w,h),Image.BOX)
    b=np.array(p).astype(float); al=b[...,3:]; b[...,:3]=np.where(al>0,b[...,:3]*255/np.maximum(al,1),0)
    q=b.clip(0,255).astype(np.uint8); op=q[...,3]>=110; q[...,:3]=quant(q[...,:3]); q[...,3]=np.where(op,255,0)
    # contorno de 1 px no escuro da paleta onde a borda ficou clara
    viz=nd.binary_dilation(op)&~op
    borda=op&~nd.binary_erosion(op); esc=G['hx'](G['RAMPAS']['escuro'][0])
    q[borda,:3]=np.where((q[borda,:3].astype(int).sum(1)>200)[:,None],esc,q[borda,:3])
    ys,xs=np.where(op); return q[ys.min():ys.max()+1,xs.min():xs.max()+1]
info={}
# ---------- mesas ----------
M=pecas(U+'4247b8af-image.png'); print('mesas',[p.shape for p in M])
kM=121/M[0].shape[1]  # mesa redonda = 121 px de largura (1,3 m na escala do Purim 1,5x)
nomesM=['redonda','redonda_gasta','quadrada','bar','balcao']
def sprite(nome,rgba,k):
    q=reduz(rgba,k); Image.fromarray(q,'RGBA').save(OUT+nome+'.png'); return q
for n,p in zip(nomesM,M):
    q=sprite('mesa_'+n,p,kM); info['mesa_'+n]={'w':q.shape[1],'h':q.shape[0]}
# tampo da redonda: centro e raio vertical da elipse de feltro (para pôr dados, copo e garrafa)
q=np.array(Image.open(OUT+'mesa_redonda.png')); fel=np.isin(q[...,:3].reshape(-1,3).dot([65536,256,1]),[int(c[1:],16) for c in G['RAMPAS']['feltro']]).reshape(q.shape[:2])
ys,xs=np.where(fel); info['mesa_redonda'].update({'feltro_cy':int(round(ys.mean())),'feltro_rx':int((xs.max()-xs.min())//2),'feltro_ry':int((ys.max()-ys.min())//2)})
# ---------- banquetas: banqueta baixa (45 cm) com assento ~40 cm = 36 px ----------
B=pecas(U+'8499b5fb-image.png'); print('banquetas',[p.shape for p in B])
kB=36/B[0].shape[1]*1.0
for n,p in zip(['couro','feltro','madeira','bar_ferro','bar_madeira','luxo'],B):
    q=sprite('banqueta_'+n,p,kB); info['banqueta_'+n]={'w':q.shape[1],'h':q.shape[0]}
json.dump(info,open(OUT+'moveis.json','w'),indent=1); print(info)
# ---------- mesa grande de 6 lugares + 6 banquetas da mesma família ----------
a=np.array(Image.open(U+'fb89bffc-image.png').convert('RGB')); m=mascara(a)
lab,n=nd.label(nd.binary_dilation(m,iterations=4)); P=[]
for i,s in enumerate(nd.find_objects(lab)):
    if (s[0].stop-s[0].start)*(s[1].stop-s[1].start)<4000: continue
    mm=m[s]&(lab[s]==i+1); P.append((s[0].start//300,s[1].start,np.dstack([a[s],(mm*255).astype(np.uint8)])))
P.sort(key=lambda t:(t[0],t[1])); P=[p for *_,p in P]; print('grande',[p.shape for p in P])
mesa=P[0]; kG=216/mesa.shape[1]  # 2,4 m de comprimento na escala do Purim 1,5x (90 px/m)
q=sprite('mesa_grande',mesa,kG); info['mesa_grande']={'w':q.shape[1],'h':q.shape[0]}
bq=[p for p in P[2:] if p.shape[0]<300]
for n,p in zip(['couro','feltro','vermelho','preto','caramelo','madeira'],bq):
    q=sprite('banquetag_'+n,p,36/p.shape[1]); info['banquetag_'+n]={'w':q.shape[1],'h':q.shape[0]}
json.dump(info,open(OUT+'moveis.json','w'),indent=1); print({k:v for k,v in info.items() if 'grande' in k or 'banquetag' in k})
for nome in ['mesa_grande','mesa_redonda_gasta']:
    q=np.array(Image.open(OUT+nome+'.png')); fel=np.isin(q[...,:3].reshape(-1,3).dot([65536,256,1]),[int(c[1:],16) for c in G['RAMPAS']['feltro']]).reshape(q.shape[:2])
    ys,xs=np.where(fel); info[nome].update({'feltro_cy':int(round(ys.mean())),'feltro_rx':int((xs.max()-xs.min())//2),'feltro_ry':int((ys.max()-ys.min())//2)})
json.dump(info,open(OUT+'moveis.json','w'),indent=1); print(info['mesa_grande'])
