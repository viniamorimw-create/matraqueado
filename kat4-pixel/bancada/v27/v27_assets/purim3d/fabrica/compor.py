# junta os passes renderizados em pixel art 4x menor: cor × luz em 3 degraus -> paleta mestra, contorno colorido, regiões e máscaras de padrão
import runpy, sys, json, numpy as np
from PIL import Image
sys.argv=['converter','mestre']; G=runpy.run_path('/home/claude/kat4px_src/andar2/converter.py', run_name='lib')
quant, limpa, contorno = G['quant'], G['limpa'], G['contorno']
OUT='/home/claude/poc3d/out'; F=4
REGCOR={1:(0.9,0.1,0.1),2:(0.1,0.9,0.1),3:(0.1,0.1,0.9),4:(0.9,0.9,0.1),5:(0.9,0.1,0.9),6:(0.1,0.9,0.9),7:(0.5,0.0,0.0),8:(0.0,0.5,0.0),9:(0.0,0.0,0.5),10:(0.5,0.5,0.0),11:(0.5,0.0,0.5)}
RC=np.array([[c*255 for c in v] for v in REGCOR.values()]); RID=np.array(list(REGCOR.keys()))
def blocos(a): h,w=a.shape[:2]; return a.reshape(h//F,F,w//F,F,*a.shape[2:])
def frame(d, anim, i):
    cor=np.array(Image.open(f'{OUT}/{d}_{anim}_{i}_cor.png').convert('RGBA')).astype(float)
    luz=np.array(Image.open(f'{OUT}/{d}_{anim}_{i}_luz.png').convert('RGBA')).astype(float)[...,0]
    reg=np.array(Image.open(f'{OUT}/{d}_{anim}_{i}_regiao.png').convert('RGBA'))
    pads={p:np.array(Image.open(f'{OUT}/{d}_{anim}_{i}_{p}.png').convert('RGBA'))[...,0]>127 for p in ('listras','manchas')}
    a=cor[...,3]/255; A=blocos(a).mean((1,3)); op=A>=0.5
    C=(blocos(cor[...,:3]*a[...,None]).sum((1,3))/np.maximum(blocos(a).sum((1,3)),1e-6)[...,None])
    L=(blocos(luz*a).sum((1,3))/np.maximum(blocos(a).sum((1,3)),1e-6))/255
    # luz em 3 degraus (luz, meio-tom, sombra)
    fat=np.where(L>0.62,1.0,np.where(L>0.40,0.80,0.62)); C=np.clip(C*fat[...,None]*1.08,0,255)
    img=np.zeros(op.shape+(4,),np.uint8); img[...,:3]=C.round(); img[...,3]=np.where(op,255,0)
    px=contorno(limpa(quant(img)))
    # região por maioria no bloco
    rr=reg[...,:3].reshape(-1,3).astype(float); idx=RID[((rr[:,None,:]-RC[None])**2).sum(-1).argmin(1)].reshape(reg.shape[:2]); idx[reg[...,3]<128]=0
    B=blocos(idx); h,w=op.shape; R=np.zeros((h,w),np.uint8)
    for y in range(h):
        for x in range(w):
            if not op[y,x]: continue
            v=B[y,:,x,:].ravel(); v=v[v>0]; R[y,x]=np.bincount(v).argmax() if len(v) else 5
    Rp=np.pad(R,1); Rp[(px[...,3]>0)&(Rp==0)]=12  # contorno
    P={p:np.pad(blocos(m.astype(float)).mean((1,3))>=0.5,1) for p,m in pads.items()}
    return px,Rp,P
DIRS=['frente','direita','costas','esquerda','diag_fd','diag_cd','diag_fe','diag_ce']
res={d:[frame(d,'andando',i) for i in range(8)]+[frame(d,'parado',0)] for d in DIRS}
# recorta todos com a mesma caixa (base = pés)
tudo=np.zeros((128+2,128+2),bool)
for l in res.values():
    for px,_,_ in l: tudo|=px[...,3]>0
ys,xs=np.where(tudo); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
import math
PES=int(round(64+0.78*math.cos(math.radians(35))*128/1.74))+1  # linha da tela onde cai a origem (os pés), +1 da margem do contorno
PE=int(y1-PES-1); print('pés na linha',PES,'pixels abaixo dos pés',PE); W,H=int(x1-x0+2),int(y1-y0)
linhas=DIRS+['parados']; at=np.zeros((H*len(linhas),W*8,4),np.uint8); rg=np.zeros_like(at); pl=np.zeros_like(at)
def put(r,c,px,R,P):
    at[r*H:(r+1)*H,c*W+1:c*W+1+(x1-x0)]=px[y0:y1,x0:x1]
    rg[r*H:(r+1)*H,c*W+1:c*W+1+(x1-x0),0]=R[y0:y1,x0:x1]; rg[r*H:(r+1)*H,c*W+1:c*W+1+(x1-x0),3]=np.where(R[y0:y1,x0:x1]>0,255,0)
    for k,(p,ch) in enumerate((('listras',0),('manchas',1))): pl[r*H:(r+1)*H,c*W+1:c*W+1+(x1-x0),ch]=np.where(P[p][y0:y1,x0:x1],255,0)
    pl[r*H:(r+1)*H,c*W+1:c*W+1+(x1-x0),3]=255
for r,d in enumerate(DIRS):
    for c in range(8): put(r,c,*res[d][c])
for c,d in enumerate(DIRS): put(len(DIRS),c,*res[d][8])
dest='/home/claude/matraqueado/kat4-pixel/assets/purim3d/'
import os; os.makedirs(dest,exist_ok=True)
Image.fromarray(at).save(dest+'purim3d.png'); Image.fromarray(rg).save(dest+'purim3d_regioes.png'); Image.fromarray(pl).save(dest+'purim3d_padroes.png')
json.dump({'celula':[W,H],'linhas':linhas,'quadros':8,'parado':{d:0 for d in DIRS},'parados':{d:i for i,d in enumerate(DIRS)},'medidas':{d:{'contato':[0],'passo_px':40} for d in DIRS},'modo':'mestre','pe':PE,'fonte':'matriz 3D (purim_anim.glb)','padroes':{'listras':'canal R','manchas':'canal G'}},open(dest+'purim3d.json','w'),ensure_ascii=False)
big=Image.fromarray(at).resize((at.shape[1]*3,at.shape[0]*3),Image.NEAREST); bg=Image.new('RGBA',big.size,(40,26,18,255)); bg.alpha_composite(big); bg.save('/tmp/purim3d_ver.png'); print('celula',W,H)
