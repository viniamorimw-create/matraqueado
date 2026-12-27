# mesa retangular de 8 lugares na vertical (folha nova, sem porta-copos), com as posições das banquetas medidas na borda da mesa
import json, numpy as np
from PIL import Image
from cortar_folha import pecas
L={}; exec(open('/home/claude/kat4px_src/moveis/salao.py').read().split('U=lambda')[0],L)
reduz,OUT=L['reduz'],L['OUT']
src=pecas('/mnt/user-data/uploads/8bd8118d-image.png',min_area=20000,dil=3)[0]
k=207/src.shape[1]                      # mesma largura da v39 (mesa central 50% maior)
q=reduz(src,k); h,w=q.shape[:2]
a=q[...,:3].astype(int); op=q[...,3]>0
verde=op&(a[...,1]>a[...,0]+20)&(a[...,1]>a[...,2]+10); ys,xs=np.where(verde)
fy0,fy1=ys.min(),ys.max(); fx0,fx1=xs.min(),xs.max()
alt=int(round(h-(fy1+12))); cx=w/2; fcy=(fy0+fy1)/2; oy=int(round(fcy+alt))
def borda(y):  # laterais do tampo nessa linha
    xs=np.where(op[int(y)])[0]; return xs.min(),xs.max()
lug=[]
for lado in (-1,1):
    for f in (0.2,0.5,0.8):
        y=fy0+f*(fy1-fy0); l,r=borda(y); x=(l-30) if lado<0 else (r+30)   # banqueta inteira fora do tampo (não fica por cima da borda)
        lug.append([int(round(x-cx)),int(round(y+alt-oy))])
lug.append([0,int(round(fy0-oy+26))])         # ponta de trás: perto o bastante para o tampo cobrir os sapatos de quem senta nela
lug.append([0,int(round(h-oy+48))])           # ponta da frente: longe o bastante para o personagem não ficar preso entre ela e a mesa
# dois chopes na borda de madeira
im=Image.fromarray(q,'RGBA'); can=Image.open(OUT+'caneca.png').convert('RGBA')
for f,lado in [(0.22,-1),(0.55,1)]:
    y=fy0+f*(fy1-fy0); l,r=borda(y); xg=np.where(verde[int(y)])[0]; x=(l+xg.min())/2 if lado<0 else (r+xg.max())/2
    im.alpha_composite(can,(int(x-can.width//2),int(y-can.height+4)))
# garrafa âmbar da casa na borda, do lado oposto ao primeiro chope (a imagem ganha espaço em cima se precisar)
gar=Image.open(OUT+'garrafa_casa_0.png').convert('RGBA'); y=fy0+0.3*(fy1-fy0); l,r=borda(y); xg=np.where(verde[int(y)])[0]; x=(r+xg.max())/2
im.alpha_composite(gar,(int(x-gar.width//2),int(y-gar.height+5)))
im.save(OUT+'mesa_retangular.png')
# banqueta da ponta da frente 50% maior (mais perto da câmera), refeita da folha no tamanho novo
F6=[p for p in pecas('/mnt/user-data/uploads/fb89bffc-image.png') if p.shape[0]<300]
BAR6=[p for p in pecas('/mnt/user-data/uploads/8499b5fb-image.png')]; alta=max(BAR6,key=lambda p:p.shape[0]); Image.fromarray(reduz(alta,38*1.3/alta.shape[1]),'RGBA').save(OUT+'banqueta_frente.png')   # banqueta alta de madeira, 30% maior (mais perto da câmera)
sq=0.40
info=json.load(open(OUT+'moveis.json'))
info['mesa_retangular']={'w':int(w),'h':int(h),'ox':int(round(cx)),'oy':oy,'alt':alt,'a':int(round(w/2-2)),'b':int(round((h-alt)/2/sq)),'sq':sq,
  'pegada':[[int(r+alt-oy),int(borda(r)[0]-cx),int(borda(r)[1]-cx)] for r in range(0,int(fy1+12),2)],   # área da mesa no chão: cada linha do tampo descida até o chão
  'feltro_rx':int((fx1-fx0)//2),'feltro_ry':int((fy1-fy0)//2),'lugares':lug}
json.dump(info,open(OUT+'moveis.json','w'),indent=1); print(info['mesa_retangular'])
im.resize((w*2,h*2),Image.NEAREST).save('/tmp/mv/ret.png')
