# chão + parede do salão (vista em pé, celular): sala 576 x 1024, parede de tijolo em cima, tapete sob a mesa grande
import numpy as np, json, random
from PIL import Image
src=open('/home/claude/kat4px_src/moveis/piso.py').read().split('# caminho gasto')[0].replace("SALA=(14*64,10*64)","SALA=(576,1152)")
G={}; exec(src,G); globals().update({k:G[k] for k in ['chao','T','K','SW','SH','SALA','quant','OUT','lumf']})
random.seed(11)
PAREDE=300  # a parede ocupa o alto da sala (o chão começa aqui)
def ajusta(x,br,sat,mul=(1,1,1)):
    f=x.astype(float); m=f.mean(2,keepdims=True); f=(m+(f-m)*sat)*br*np.array(mul); return f.clip(0,255).astype(np.uint8)
CX=SW/2; RUG=(288,790,290,440)  # tapete na vertical, sob a mesa comprida  # centro x, y, largura, altura (px do jogo)
def gasto(x,y): return abs(x-CX)<300 and (PAREDE/K)<y<(RUG[1]-RUG[3]/2)/K and random.random()<0.5
F=ajusta(chao(SW,SH,gasto),0.92,0.82)
# parede de tijolos: a lajota da folha esquentada para tijolo, com rodapé de madeira e a tira de latão
P=round(PAREDE/K); ped=T[6]; par=np.zeros((P,SW,3),np.uint8)
for yy in range(0,P,ped.shape[0]):
    for xx in range(0,SW,ped.shape[1]): h=min(ped.shape[0],P-yy); w=min(ped.shape[1],SW-xx); par[yy:yy+h,xx:xx+w]=ped[:h,:w]
F[:P]=ajusta(par,0.95,1.0,(1.35,0.85,0.72))
rod=T[8][:120]; F[P-120:P]=np.concatenate([rod]*(SW//rod.shape[1]+1),1)[:, :SW]
tr=T[7]; L=lumf(tr).mean(1); y0=int(np.argmax(L[len(L)//4:3*len(L)//4]))+len(L)//4; faixa=tr[y0-14:y0+14]
F[P-134:P-106]=np.concatenate([faixa]*(SW//faixa.shape[1]+1),1)[:, :SW]
# tapete grande sob a mesa de 6
tap=T[4]; fr=T[5]; RW,RH=round(RUG[2]/K),round(RUG[3]/K)
miolo=np.array(Image.fromarray(tap).resize((RW,RH),Image.LANCZOS)); franja=np.array(Image.fromarray(fr[:70]).resize((RW,63),Image.LANCZOS))
cx,cy=round(RUG[0]/K),round(RUG[1]/K); x0,y0=cx-RW//2,cy-RH//2
F[y0:y0+RH,x0:x0+RW]=miolo; F[y0-63:y0,x0:x0+RW]=franja; F[y0+RH:y0+RH+63,x0:x0+RW]=franja[::-1]
q=quant(np.array(Image.fromarray(F).resize(SALA,Image.BOX))).astype(np.uint8)
Image.fromarray(q).save(OUT+'chao_lobby_base.png'); json.dump({'w':SALA[0],'h':SALA[1],'parede_ate':PAREDE,'tapete':RUG},open(OUT+'chao_lobby.json','w')); print('ok')
