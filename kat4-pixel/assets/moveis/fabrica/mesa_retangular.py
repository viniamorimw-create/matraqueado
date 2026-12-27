# mesa retangular de 8 lugares na vertical (folha do ChatGPT), com as posições dos porta-copos e das banquetas
import json, numpy as np
from PIL import Image
from scipy import ndimage as nd
from cortar_folha import pecas
L={}; exec(open('/home/claude/kat4px_src/moveis/salao.py').read().split('U=lambda')[0],L)
reduz,OUT=L['reduz'],L['OUT']
P=pecas('/mnt/user-data/uploads/58fb9233-image.png',min_area=20000,dil=3); src=P[3]
E=1.8; k=117*E/src.shape[1]           # 1,3 m de largura na escala do Purim 1,5x, 80% maior (mais 50% sobre a anterior) pra ser a mesa principal
q=reduz(src,k); Image.fromarray(q,'RGBA').save(OUT+'mesa_retangular.png'); h,w=q.shape[:2]
# porta-copos (anéis dourados) e feltro, medidos na folha e passados para a escala do jogo
a=src[...,:3].astype(int); op=src[...,3]>0
ouro=op&(a[...,0]>190)&(a[...,1]>140)&(a[...,2]<90)
lab,n=nd.label(nd.binary_closing(ouro,iterations=2)); cs=[]
for i,s in enumerate(nd.find_objects(lab)):
    hh,ww=s[0].stop-s[0].start,s[1].stop-s[1].start
    if 18<ww<70 and 12<hh<55: cs.append(((s[1].start+s[1].stop)/2*k,(s[0].start+s[0].stop)/2*k))
verde=op&(a[...,1]>a[...,0]+25)&(a[...,1]>a[...,2]+25); ys,xs=np.where(verde)
fx0,fx1,fy0,fy1=xs.min()*k,xs.max()*k,ys.min()*k,ys.max()*k
# altura do tampo na tela: dos pés da frente até a borda da frente do tampo
alt=round(h-(fy1+6))
cx=w/2; fcy=(fy0+fy1)/2; oy=round(fcy+alt)    # ponto do chão sob o centro do tampo
lados=sorted([c for c in cs if abs(c[0]-cx)>20],key=lambda c:(c[0]>cx,c[1])); pontas=sorted([c for c in cs if abs(c[0]-cx)<=20],key=lambda c:c[1])
print('porta-copos',len(cs),'lados',len(lados),'pontas',len(pontas),'feltro',round(fx1-fx0),round(fy1-fy0),'alt',alt,'tam',w,h)
# os anéis encostam no fio dourado e nem todos se separam: as fileiras dos lados vêm da medida da folha (3 de cada lado, espaçadas igualmente)
FIL=[round(-46*E),round(-3*E),round(37*E)]; XL=round(42*E)
cs=[(cx+sx*XL,fcy+fy) for sx in (-1,1) for fy in FIL]+[(cx,fcy-73*E),(cx,fcy+74*E)]
lados=[c for c in cs if abs(c[0]-cx)>20]; pontas=[c for c in cs if abs(c[0]-cx)<=20]
lug=[]
for (x,y) in lados: lug.append([round(x-cx+(-32 if x<cx else 32)), round(y+alt-oy)])   # banqueta ao lado do porta-copo, no chão
top=min(pontas,key=lambda c:c[1]); bot=max(pontas,key=lambda c:c[1])
lug.append([0, round(top[1]-oy+14)])          # ponta de trás: o assento aparece por trás do tampo
lug.append([0, round(bot[1]+alt+26-oy)])      # ponta da frente
sq=0.40; fa=(fx1-fx0)/2; fb=(fy1-fy0)/2/sq
# dois chopes em porta-copos
im=Image.fromarray(q,'RGBA'); cans=[Image.open(OUT+'caneca.png').convert('RGBA'),Image.open(OUT+'caneca2.png').convert('RGBA')]
for i,(x,y) in enumerate([cs[0],cs[4]]): c=cans[i%2]; im.alpha_composite(c,(int(x-c.width//2),int(y-c.height+4)))
im.save(OUT+'mesa_retangular.png')
info=json.load(open(OUT+'moveis.json'))
info['mesa_retangular']={'w':int(w),'h':int(h),'ox':int(round(cx)),'oy':int(oy),'alt':int(alt),'a':int(round(w/2-2)),'b':int(round((h-alt)/2/sq)),'sq':sq,
  'feltro_rx':int(round(fa)),'feltro_ry':int(round(fb*sq)),'lugares':lug,'porta_copos':[[round(x-cx),round(y-fcy)] for x,y in cs]}
json.dump(info,open(OUT+'moveis.json','w'),indent=1); print(info['mesa_retangular'])
Image.fromarray(q,'RGBA').resize((w*3,h*3),Image.NEAREST).save('/tmp/mv/ret.png')
