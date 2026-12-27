# peças do salão (parede, fundo do bar, decoração, frente) e interface, das folhas do ChatGPT
import json, numpy as np, runpy
from PIL import Image
from cortar_folha import pecas
src=open('/home/claude/kat4px_src/moveis/recortar.py').read().split('def mascara')[0]; G={}; exec(src,G); quant=G['quant']
OUT=G['OUT']; UI='/home/claude/matraqueado/kat4-pixel/assets/ui/'; import os; os.makedirs(UI,exist_ok=True)
from scipy import ndimage as nd
def reduz(rgba,k,q=True,borda=True):
    im=Image.fromarray(rgba,'RGBA'); w,h=max(1,round(im.width*k)),max(1,round(im.height*k))
    a=np.array(im).astype(float); a[...,:3]*=a[...,3:]/255; p=Image.fromarray(a.clip(0,255).astype(np.uint8),'RGBA').resize((w,h),Image.BOX)
    b=np.array(p).astype(float); al=b[...,3:]; b[...,:3]=np.where(al>0,b[...,:3]*255/np.maximum(al,1),0)
    o=b.clip(0,255).astype(np.uint8); op=o[...,3]>=110
    if q: o[...,:3]=quant(o[...,:3])
    o[...,3]=np.where(op,255,0)
    if borda:
        bd=op&~nd.binary_erosion(op); esc=G['G']['hx'](G['G']['RAMPAS']['escuro'][0]); o[bd,:3]=np.where((o[bd,:3].astype(int).sum(1)>200)[:,None],esc,o[bd,:3])
    ys,xs=np.where(op); return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
U=lambda n:'/mnt/user-data/uploads/'+n+'-image.png'
PAR=pecas(U('6e7396dc')); BAR=pecas(U('c0201b05')); DEC=pecas(U('2e2d5f6c')); FRE=pecas(U('c4fd82e7')); INT=pecas(U('e8878794'))
S={}
OBJ=pecas(U('f6d6849d')); CASA=pecas(U('35dde3c8')); DET=pecas(U('736b7ade'))   # objetos de chão, garrafas e copos da casa, detalhes
def salva(nome,arr): Image.fromarray(arr,'RGBA').save(OUT+nome+'.png'); S[nome]={'w':arr.shape[1],'h':arr.shape[0]}; return arr
# ---------- fundo do bar ----------
placa=salva('placa',reduz(BAR[0],216/BAR[0].shape[1]))
H=G['G']['hx']; VERM=H('#c42a2e'); VERM2=H('#8f1424'); CREME=H('#ead2b2'); OURO=H('#d0a040')
ESTRELA5=["..X..","XXXXX",".XXX.",".X.X."]   # estrela vermelha da casa (5 x 4)
def poe_estrela(a,cx,cy,fundo=True):
    if fundo: a[cy-1:cy+4,cx-3:cx+4,:3]=CREME
    for j,l in enumerate(ESTRELA5):
        for i,c in enumerate(l):
            if c=='X' and 0<=cy+j<a.shape[0] and 0<=cx-2+i<a.shape[1] and a[cy+j,cx-2+i,3]: a[cy+j,cx-2+i,:3]=VERM
def estrelas_nos_rotulos(a,cada=2):
    c=a[...,:3].astype(int); cl=(c.sum(2)>420)&(a[...,3]>0)&(c[...,0]>c[...,2]+20)   # rótulos creme/claros
    lab,n=nd.label(cl); obj=nd.find_objects(lab); k=0
    for i,sl in enumerate(obj):
        hh,ww=sl[0].stop-sl[0].start, sl[1].stop-sl[1].start
        if hh<5 or ww<5 or hh>16 or ww>12: continue   # só o rótulo grande do corpo (não o do gargalo)
        if k%3!=2: poe_estrela(a,(sl[1].start+sl[1].stop)//2,(sl[0].start+sl[0].stop)//2-1,fundo=True)
        k+=1
    return a
estante=salva('estante',estrelas_nos_rotulos(reduz(BAR[1],270/BAR[1].shape[1]),2)); prat=salva('prateleira',estrelas_nos_rotulos(reduz(BAR[4],84/BAR[4].shape[1]),2))
garr=[reduz(BAR[i],32/BAR[i].shape[0]) for i in (3,5,6)]; canecas=[reduz(CASA[4],23/CASA[4].shape[0])]*2  # caneca de chope cheia (folha da casa), do mesmo tamanho das canecas da bandeja do balcão # tamanho usado nas mesas e prateleiras
garrB=[reduz(BAR[i],42/BAR[i].shape[0]) for i in (3,5,6)]; canecasB=[reduz(BAR[i],25/BAR[i].shape[0]) for i in (7,8)]  # maiores, para o balcão
balc=reduz(BAR[2],300/BAR[2].shape[1])
ESTRELA7=["...X...","..XXX..","XXXXXXX",".XXXXX.",".XX.XX.",".X...X."]
def garrafa_estrela(base,grande=False):  # garrafa da casa: rótulo creme com borda dourada e a estrela vermelha
    g=base.copy(); h,w=g.shape[:2]; cx=w//2; cy=int(h*0.56)
    if not grande:
        g[cy-2:cy+5,max(1,cx-3):cx+4,:3]=CREME; g[cy-2,max(1,cx-3):cx+4,:3]=OURO; g[cy+4,max(1,cx-3):cx+4,:3]=OURO; poe_estrela(g,cx,cy-1,False); return g
    x0,x1=max(1,cx-5),min(w-1,cx+6); g[cy-4:cy+6,x0:x1,:3]=CREME; g[cy-4,x0:x1,:3]=OURO; g[cy+5,x0:x1,:3]=OURO
    for jj,l in enumerate(ESTRELA7):
        for ii,c in enumerate(l):
            if c=='X' and g[cy-3+jj,cx-3+ii,3]: g[cy-3+jj,cx-3+ii,:3]=VERM
    return g
estr=[garrafa_estrela(garr[i]) for i in (0,1,2)]
salva('garrafa_estrela',estr[1]); salva('caneca',canecas[0]); salva('caneca2',canecas[1])
# garrafas e canecas em cima do balcão: poucas, maiores e agrupadas no meio do tampo (não na beirada)
estrB=[garrafa_estrela(garrB[i],True) for i in (0,1,2)]
SOB=30; base=Image.fromarray(balc,'RGBA'); B=Image.new('RGBA',(base.width,base.height+SOB)); B.alpha_composite(base,(0,SOB))
meio=SOB+int(balc.shape[0]*0.17)   # linha do meio do tampo (de frente pra trás)
def bandeja_com(caneca):  # bandeja de latão desenhada aqui, com 3 cópias da MESMA caneca usada no jogo todo
    W_,H_=64,48; b=np.zeros((H_,W_,4),np.uint8); cx_,cy_,rx,ry=W_/2,H_-14,30,11
    yy,xx=np.mgrid[0:H_,0:W_]; e=((xx-cx_)/rx)**2+((yy-cy_)/ry)**2; e2=((xx-cx_)/rx)**2+((yy-cy_-3)/ry)**2
    hx_=G['G']['hx']
    b[(e2<=1)]=[*hx_('#45180f'),255]                          # espessura (lado da bandeja)
    b[(e<=1)]=[*hx_('#d0a040'),255]; b[(e<=0.78)]=[*hx_('#5e2213'),255]; b[(e<=0.78)&(yy<cy_-2)]=[*hx_('#45180f'),255]
    op=b[...,3]>0; r=nd.binary_dilation(op)&~op; b[r]=[*hx_(G['G']['RAMPAS']['escuro'][0]),255]
    im=Image.fromarray(b,'RGBA'); c=Image.fromarray(caneca,'RGBA')
    for dx,dy in [(-1,-9),(-13,-3),(11,0)]:   # atrás no meio, esquerda, frente à direita
        im.alpha_composite(c,(int(cx_+dx-c.width//2),int(cy_+dy-c.height+4)))
    return np.array(im)
casa=[reduz(CASA[i],42/CASA[i].shape[0]) for i in (0,1,2,3)]; bandeja=bandeja_com(canecas[0]); uisque=reduz(CASA[6],17/CASA[6].shape[0])
for i,a in enumerate(casa): salva('garrafa_casa_%d'%i,a)
for x,a in [(84,casa[0]),(108,uisque),(150,bandeja),(194,casa[1]),(216,casa[2])]:   # nada encostado na bandeja
    B.alpha_composite(Image.fromarray(a,'RGBA'),(x-a.shape[1]//2,meio-a.shape[0]))
salva('balcao_salao',np.array(B))
# canecas de chope em cima das mesas redondas (cópias das mesas, a original fica igual)
MI=json.load(open(OUT+'moveis.json'))
for nome,itens in [('mesa_redonda',[(18,-2,0)]),('mesa_redonda_gasta',[(-20,0,1)])]:   # um chope e uma garrafa âmbar da casa (estrela vermelha) por mesa
    base=Image.open(OUT+nome+'.png').convert('RGBA'); f=MI[nome]; cx=base.width//2; TOPO=26
    m=Image.new('RGBA',(base.width,base.height+TOPO)); m.alpha_composite(base,(0,TOPO))   # espaço em cima pra garrafa não ser cortada
    g=Image.fromarray(casa[0],'RGBA'); gx=-itens[0][0]
    m.alpha_composite(g,(cx+gx-g.width//2,TOPO+f['feltro_cy']-6-g.height+3))
    for dx,dy,i in itens: c=Image.fromarray(canecas[i],'RGBA'); m.alpha_composite(c,(cx+dx-c.width//2,TOPO+f['feltro_cy']+dy-c.height+3))
    m.save(OUT+nome+'_chopp.png'); S[nome+'_chopp']={'w':m.width,'h':m.height}
# ---------- decoração ----------
porta=salva('porta',reduz(DEC[0],176/DEC[0].shape[0]))
luz=salva('luminaria',reduz(DEC[1],74/DEC[1].shape[0])); salva('luminaria_apagada',reduz(DEC[2],74/DEC[2].shape[0]))
salva('quadro_dados',reduz(DEC[3],58/DEC[3].shape[1])); salva('quadro_gato',reduz(DEC[4],56/DEC[4].shape[1]))
salva('poster',reduz(DEC[5],70/DEC[5].shape[1])); salva('arandela',reduz(DEC[6],40/DEC[6].shape[1])); salva('relogio',reduz(DEC[7],46/DEC[7].shape[1]))
# ---------- parede ----------
tij=reduz(PAR[0],0.5,borda=False)[1:-1,1:-1]; lam=reduz(PAR[1],0.5,borda=False)
lam=lam[int(lam.shape[0]*0.6):-1,1:-1]   # só o lambri (corrimão + tábuas + rodapé)
viga=reduz(PAR[2],0.5,borda=False); pilar=salva('pilar',reduz(PAR[3],0.62)); janela=salva('janela',reduz(PAR[5],62/PAR[5].shape[1]))
# ---------- frente ----------
k=72/FRE[0].shape[0]; salva('parapeito',reduz(FRE[0],k)); salva('poste',reduz(FRE[1],k)); salva('escada',reduz(FRE[2],150/FRE[2].shape[1])); salva('floreira',reduz(FRE[3],96/FRE[3].shape[1]))
# ---------- monta a parede do fundo (576 x 300) por cima do chão ----------
W,PH=576,300
chao=Image.open(OUT+'chao_lobby_base.png').convert('RGBA'); P=Image.new('RGBA',(W,PH))
for y in range(0,PH,tij.shape[0]):
    for x in range(0,W,tij.shape[1]): P.alpha_composite(Image.fromarray(tij,'RGBA'),(x,y))
for x in range(0,W,lam.shape[1]): P.alpha_composite(Image.fromarray(lam,'RGBA'),(x,PH-lam.shape[0]))
vm=viga[:, viga.shape[1]//4:3*viga.shape[1]//4]
for x in range(0,W,vm.shape[1]): P.alpha_composite(Image.fromarray(vm,'RGBA'),(x,0))
def pos(a,x,y): P.alpha_composite(Image.fromarray(a,'RGBA') if isinstance(a,np.ndarray) else a,(int(x),int(y)))
pos(pilar,-pilar.shape[1]//3,PH-pilar.shape[0]); pos(pilar,W-pilar.shape[1]*2//3,PH-pilar.shape[0])
pos(porta,26,PH-porta.shape[0]-2)
pos(estante,W//2-estante.shape[1]//2,PH-estante.shape[0]-34)
pos(placa,W//2-placa.shape[1]//2,18)
pos(prat,30,70); pos(np.array(Image.open(OUT+'prateleira.png')),W-30-prat.shape[1],70)
neon=salva('neon_estrela',reduz(DET[0],54/DET[0].shape[1])); DET2=pecas(U('b8f75f58')); alvo=salva('alvo_dardos',reduz(DET2[1],46/DET2[1].shape[1]))   # alvo de dardos da folha nova
pos(neon,W-108,92); pos(alvo,W//2+estante.shape[1]//2+10,172)   # alvo de dardos à esquerda, perto da estante
pos(np.array(Image.open(OUT+'arandela.png')),W//2-estante.shape[1]//2-46,120); pos(np.array(Image.open(OUT+'arandela.png'))[:, ::-1],W//2+estante.shape[1]//2+6,120)
# janela fica de fora (não coube sem cobrir o quadro e o lambri)
chao.alpha_composite(P,(0,0))
tr=Image.fromarray(reduz(DET[5],176/DET[5].shape[1]),'RGBA'); chao.alpha_composite(tr,(476-tr.width//2,946-tr.height//2))
def contorna(a):
    op=a[...,3]>0; p=np.pad(a,((1,1),(1,1),(0,0))); po=np.pad(op,1); r=nd.binary_dilation(po)&~po
    p[r,:3]=G['G']['hx'](G['G']['RAMPAS']['escuro'][0]); p[r,3]=255; return p
for i in range(3): salva('jukebox_%d'%i,contorna(reduz(OBJ[i],124/OBJ[i].shape[0])))
for nome,p,alt in [('planta_grande',OBJ[3],104),('planta_pequena',OBJ[4],52),('barril',OBJ[5],78),('barris',OBJ[6],92),('cabideiro',OBJ[7],150),('caixote',OBJ[8],44),
                   ('engradado',CASA[8],46),('piano',DET[4],118),('cofre',DET[3],58),('cuspideira',DET[6],44),('lousa',DET[2],60),('placa_dados',DET[7],52)]:
    salva(nome,reduz(p,alt/p.shape[0]))
# luminárias penduradas na frente da parede
for x in (150,W-150-luz.shape[1]): chao.alpha_composite(Image.fromarray(luz,'RGBA'),(x,40))
chao.save(OUT+'chao_lobby.png')
json.dump(S,open(OUT+'salao.json','w'),indent=1)
# ---------- interface: só reduz (sem paleta), mostrada ampliada com pixel nítido ----------
nomes=['retrato','caixa_ouro','caixa_ficha','engrenagem','b_jogar','b_ranking','b_loja','b_menu']
for n,p in zip(nomes,INT[:8]): Image.fromarray(reduz(p,0.2,q=False,borda=False),'RGBA').save(UI+n+'.png')
resto=INT[8:]
cor=lambda p: p[...,:3][p[...,3]>0].mean(0)
press=[p for p in resto if p.shape[0]>200 and p.shape[1]>200 and p.shape[0]<260]; abxy=[p for p in resto if p.shape[0]<170]; joy=[p for p in resto if p.shape[0]>280]
for n,p in zip(['b_jogar_on','b_ranking_on','b_loja_on','b_menu_on'],press): Image.fromarray(reduz(p,0.2,q=False,borda=False),'RGBA').save(UI+n+'.png')
for p in abxy:
    r,g,b=cor(p); n='x' if b>r and b>g else 'y' if g>r and g>b else 'a' if r>g*1.6 else 'b'
    Image.fromarray(reduz(p,0.25,q=False,borda=False),'RGBA').save(UI+'bt_'+n+'.png')
print(S); print(os.listdir(UI))
