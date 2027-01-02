from roupas import *
# ---------- utilidades de camadas ----------
def el(x,y,rx,ry,ang=0.):
    X=(xx-x)*cos(ang)+(yy-y)*sin(ang);Y=-(xx-x)*sin(ang)+(yy-y)*cos(ang);nx,ny=X/rx,Y/ry;return np.hypot(nx,ny),nx,ny
def tom(nx,ny,esc=0.):
    z=np.sqrt(np.clip(1-nx**2-ny**2,.02,1));n=np.dstack([nx,ny,z]);n/=np.linalg.norm(n,axis=-1,keepdims=True);return np.clip(n@LUZ,0,1)-esc
def poli(pts):
    from PIL import ImageDraw
    K=4;im=Image.new('L',(W*K,H*K));ImageDraw.Draw(im).polygon([(x*K+K/2,y*K+K/2) for x,y in pts],fill=255);return np.array(im.resize((W,H),Image.BOX))>110
def poe(img,m,ra,t,linha=True,dentro=False):
    if linha: e=ndi.binary_dilation(m)&~m;img[e]=OUT+(255,)
    pinta(img,m,ra,np.clip((np.broadcast_to(t,(H,W))-.26)/.80,0,.999),.09)
fp=np.clip(FIOS,-1.6,1.6)*.06
def pontas(nx,ny,n,amp,fase=0.,vies=1.): th=np.arctan2(ny,nx);s=((th*n/(2*pi)+fase)%1);return amp*(1-np.abs(2*s**vies-1))
X0,Y0=CX,67

# coordenadas relativas ao queixo (X0,Y0); cada função devolve a imagem de uma vista
def nova(): return np.zeros((H,W,4),np.uint8)
def tomE(x,y,rx,ry): d,nx,ny=el(X0+x,Y0+y,rx,ry);return d<1,tom(nx,ny)
def borda_chapeu(img,v,y,rx,ry,ra,esc=0):
    m,t=tomE(0,y,rx,ry);poe(img,m,ra,t+.05-esc)
def palha(v):
    g=nova();inc=0
    borda_chapeu(g,v,-32,29,5.2,'tecido2');m=poli([(X0-14,Y0-33),(X0-12.5,Y0-43),(X0-8,Y0-46),(X0+8,Y0-46),(X0+12.5,Y0-43),(X0+14,Y0-33)]);tr=((yy*1.0+np.floor(xx/2)%2)%3<1)*-.14
    poe(g,m,'tecido2',.85-(xx-X0)*.013+tr);poe(g,m&(yy>Y0-37.5),'tecido',.6-(xx-X0)*.01,False);return g
def cartola(v):
    g=nova();borda_chapeu(g,v,-33,20,3.6,'tecido');m=poli([(X0-12,Y0-33),(X0-13,Y0-55),(X0+13,Y0-55),(X0+12,Y0-33)]);poe(g,m,'tecido',.72-(xx-X0)*.018);poe(g,m&(yy>Y0-38),'tecido2',.6-(xx-X0)*.012,False);return g
def boina(v):
    g=nova();dx=4 if v=='d' else 0;m,t=tomE(-dx,-37,21,7.5);poe(g,m,'tecido',t+((xx-X0+dx)%7<1)*-.1)
    if v!='c': m,t=tomE(8 if v=='d' else 0,-32,13,3.4);poe(g,m,'tecido',t-.12)
    m,t=tomE(-dx,-44.5,2,1.4);poe(g,m,'tecido',t);return g
def bone(v):
    g=nova();d,nx,ny=el(X0,Y0-32,18.5,13.5);m=(d<1)&(yy<Y0-30);poe(g,m,'tecido',tom(nx,ny)+.05)
    if v=='f': m,t=tomE(0,-29.5,15.5,4.2);poe(g,m,'tecido2',t+.1);q=(np.abs(xx-X0)<4)&(np.abs(yy-Y0+38)<2.6);poe(g,q,'tecido2',.7,False)
    if v=='d': m=poli([(X0+12,Y0-34),(X0+31,Y0-30),(X0+31,Y0-27.5),(X0+10,Y0-29)]);poe(g,m,'tecido2',.75-(yy-Y0+34)*.05)
    if v=='c': m,t=tomE(0,-31,6,2.6);poe(g,m,'tecido2',t)
    return g
def gorro(v):
    g=nova();d,nx,ny=el(X0,Y0-31,19.5,16.5);m=(d<1)&(yy<Y0-31);poe(g,m,'tecido',tom(nx,ny)+((xx-X0)%4<1.2)*-.12)
    m=(np.abs(xx-X0)<20-np.abs(yy-Y0+30)*.4)&(np.abs(yy-Y0+30)<3.1);poe(g,m,'tecido2',.75-(xx-X0)*.01+((xx-X0)%3<1)*-.14);m,t=tomE(0,-49,4.6,4.4);poe(g,m,'tecido2',t+FIOS*.06);return g
def coroa(v):
    g=nova();p=[(-13,-33),(-14,-45),(-8,-39),(-4.5,-48),(0,-40),(4.5,-48),(8,-39),(14,-45),(13,-33)];m=poli([(X0+a,Y0+b) for a,b in p]);poe(g,m,'metal',.85-(xx-X0)*.014)
    poe(g,m&(yy>Y0-35.5),'metal',.45,False)
    for x in(-8,0,8): q=el(X0+x,Y0-37.2,1.5,1.5)[0]<1;poe(g,q,'tecido',.8,False)
    return g
def laco(v,y=-36,x=13,e=1.):
    g=nova();x=x if v!='d' else -6
    for L in(-1,1): m=poli([(X0+x,Y0+y),(X0+x+L*9*e,Y0+y-5*e),(X0+x+L*10*e,Y0+y),(X0+x+L*9*e,Y0+y+5*e)]);poe(g,m,'tecido',.8-np.abs(yy-Y0-y)*.06-L*.06)
    m,t=tomE(x,y,2.6*e,2.8*e);poe(g,m,'tecido',t+.1);return g
def flor(v):
    g=nova();x,y=(14,-34) if v!='d' else (-3,-35)
    for k in range(5):
        a=k*2*pi/5-pi/2;m,t=tomE(x+4*cos(a),y+4*sin(a),3,3);poe(g,m,'tecido',t+.1)
    m,t=tomE(x,y,2.2,2.2);poe(g,m,'metal',t+.1,False);return g
def chifre(v):
    g=nova()
    for L in((-1,1) if v!='d' else (1,)):
        bx=12*L if v!='d' else 7;p=capsula([(X0+bx,Y0-34),(X0+bx+(L*3 if v!='d' else 3),Y0-40),(X0+bx+(L*2 if v!='d' else 1),Y0-47)],[3,2.3,1],'c');poe(g,p.m,'tecido',p.t+.05)
    return g
def aro(g,cx,cy,rx,ry,ra,vid=None):
    d=el(X0+cx,Y0+cy,rx,ry)[0];d2=el(X0+cx,Y0+cy,rx-1.5,ry-1.5)[0]
    if vid: poe(g,d2<1,vid[0],vid[1]-(yy-Y0-cy)*.05+(np.abs((xx-X0-cx)+(yy-Y0-cy)+2)<1)*.4,False)
    m=(d<1)&(d2>=1);poe(g,m,ra,.65-(yy-Y0-cy)*.03,False)
def oculos(v,vid=None):
    g=nova()
    if v=='c': return g
    if v=='f':
        for L in(-1,1): aro(g,L*8.2,-15.6,6.6,6.2,'metal',vid)
        m=(np.abs(xx-X0)<2.2)&(np.abs(yy-Y0+16.6)<.8);poe(g,m,'metal',.5,False)
        for L in(-1,1): m=((xx-X0)*L>14.5)&((xx-X0)*L<21)&(np.abs(yy-Y0+16.6)<.8);poe(g,m,'metal',.5,False)
    else:
        m=(xx-X0>-3)&(xx-X0<9)&(np.abs(yy-Y0+16.6)<.8);poe(g,m,'metal',.5,False);aro(g,14.2,-15.6,5,6,'metal',vid)
    return g
def escuros(v): return oculos(v,('mancha_',.5))
def tapa(v):
    g=nova()
    if v=='f':
        m=np.abs((yy-Y0+22)+(xx-X0)*.28)<1;m&=(np.abs(xx-X0)<20);poe(g,m,'couro',.5,False);m=poli([(X0-14.5,Y0-20),(X0-3,Y0-21),(X0-3.6,Y0-13),(X0-8,Y0-9.5),(X0-13.5,Y0-12.5)]);poe(g,m,'couro',.8-(yy-Y0+20)*.03)
    elif v=='d': # o olho tapado é o direito do personagem: aparece quando ele olha pra direita
        m=np.abs((yy-Y0+23)-(xx-X0)*.16)<1;m&=(xx-X0>-19)&(xx-X0<16);poe(g,m,'couro',.5,False);m=poli([(X0+9,Y0-21),(X0+18,Y0-20),(X0+18.5,Y0-13),(X0+14.5,Y0-9.5),(X0+10,Y0-12.5)]);poe(g,m,'couro',.8-(yy-Y0+20)*.03)
    else:
        m=np.abs((yy-Y0+25)-(xx-X0)*(.16 if v=='c' else .1))<1;m&=(np.abs(xx-X0)<(21 if v=='c' else 18));poe(g,m,'couro',.5,False)
    return g
# pescoço
def lenco(v):
    g=nova()
    if v=='f': m=poli([(X0-13,Y0-3),(X0+13,Y0-3),(X0+6,Y0+8),(X0,Y0+17),(X0-6,Y0+8)]);poe(g,m,'tecido',.85-(yy-Y0)*.02-(xx-X0)*.008+(np.abs((xx-X0)*.9+(yy-Y0)-4)%9<1)*-.2)
    elif v=='c': m,t=tomE(0,1,12.5,4);poe(g,m,'tecido',t);m=poli([(X0-2,Y0+2),(X0-7,Y0+11),(X0-1,Y0+8)]);poe(g,m,'tecido',.6);m=poli([(X0+2,Y0+2),(X0+6,Y0+11),(X0+1,Y0+8)]);poe(g,m,'tecido',.5);m,t=tomE(0,2.5,2.6,2.4);poe(g,m,'tecido',t+.1)
    else: m=poli([(X0-11,Y0-3),(X0+8,Y0-4),(X0+10,Y0+4),(X0+7,Y0+15),(X0+1,Y0+6),(X0-10,Y0+2)]);poe(g,m,'tecido',.8-(yy-Y0)*.02-(xx-X0)*.006)
    return g
def borboleta(v):
    if v=='c': g=nova();m=(np.abs(xx-X0)<9)&(np.abs(yy-Y0-2)<1.3);poe(g,m,'tecido',.55);return g
    g=nova();x=0 if v=='f' else 6;e=1 if v=='f' else .62
    for L in(-1,1): m=poli([(X0+x,Y0+4),(X0+x+L*9*e,Y0-.5),(X0+x+L*9.5*e,Y0+4),(X0+x+L*9*e,Y0+8.5)]);poe(g,m,'tecido',.82-np.abs(yy-Y0-4)*.05)
    m,t=tomE(x,4,2.3,2.7);poe(g,m,'tecido',t+.1);return g
def gravata(v):
    if v=='c': return borboleta('c')
    g=nova();x=0 if v=='f' else 8;e=1 if v=='f' else .6;m=poli([(X0+x-2.6*e,Y0+4),(X0+x+2.6*e,Y0+4),(X0+x+4.6*e,Y0+23),(X0+x,Y0+28),(X0+x-4.6*e,Y0+23)]);poe(g,m,'tecido',.8-(xx-X0-x)*.04+(((yy+xx)%7)<1.6)*-.2);m=poli([(X0+x-3.6*e,Y0-.5),(X0+x+3.6*e,Y0-.5),(X0+x+2.4*e,Y0+5),(X0+x-2.4*e,Y0+5)]);poe(g,m,'tecido',.9);return g
def cachecol(v):
    g=nova();
    if v!='c':
        x=6 if v=='f' else 3;m=poli([(X0+x-4,Y0+3),(X0+x+4,Y0+3),(X0+x+5,Y0+25),(X0+x-3.5,Y0+25)]);li=((yy-Y0)%7<2.6);poe(g,m,'tecido',.75-(xx-X0-x)*.03);poe(g,m&li,'tecido2',.75-(xx-X0-x)*.03,False);poe(g,m&(yy>Y0+22)&((xx-X0)%2<1),'tecido',.3,False)
    m,t=tomE(0 if v!='d' else -1,1.5,15 if v!='d' else 12.5,5.4);poe(g,m,'tecido',t+.05);poe(g,m&((xx-X0+(yy-Y0)*.5)%9<3),'tecido2',t,False);return g
def colar(v):
    g=nova()
    if v=='c': return g
    x=0 if v=='f' else 6;d=el(X0+x,Y0-1,9 if v=='f' else 5.5,11)[0];m=(d<1.06)&(d>.93)&(yy>Y0);poe(g,m&((xx+yy)%3>.9),'metal',.7,False);m,t=tomE(x,11.5,2.6,2.9);poe(g,m,'metal',t+.1);return g
def coleira(v):
    g=nova();r=12.5 if v!='d' else 9.5;x=0 if v!='d' else 1.5;d,nx,ny=el(X0+x,Y0-1,r,5.4);m=(d<1)&(yy>Y0-1);poe(g,m,'tecido',.75-nx*.25)
    if v!='c': m,t=tomE(0 if v=='f' else 8,6,3,3);poe(g,m,'metal',t+.12);q=(np.abs(xx-X0-(0 if v=='f' else 8))<.6)&(yy>Y0+6)&(yy<Y0+8.6);g[q]=OUT+(255,)
    return g
R['mancha_']=[hx(c) for c in '#15131c #25222f #3b3747 #5c576c'.split()]
CAB={'palha':('Chapéu de palha',palha),'cartola':('Cartola',cartola),'boina':('Boina',boina),'bone':('Boné',bone),'gorro':('Gorro',gorro),'coroa':('Coroa',coroa),'laco':('Laço',laco),'flor':('Flor',flor),'chifres':('Chifrinhos',chifre)}
ROS={'oculos':('Óculos',oculos),'escuros':('Óculos escuros',escuros),'tapa':('Tapa-olho',tapa)}
PES={'lenco':('Lenço',lenco),'cachecol':('Cachecol',cachecol),'borboleta':('Gravata-borboleta',borboleta),'gravata':('Gravata',gravata),'colar':('Medalhão',colar),'coleira':('Coleira com guizo',coleira)}
# ---------- capa (costas) ----------
def capa(r,c):
    v=viste(r,c)
    if v=='e': return capa(*par(r,c))[:,::-1]
    g=nova();a=ancora(r,c);y=a[1];ph=passo(c) if anda(r) else 0;s=r==5;f=y+(58 if not s else 42);o=2*sin(2*ph) if anda(r) else 0
    on=np.sin((xx-CX)*.55)*.12
    if v=='c': m=poli([(a[0]-13,y),(a[0]+13,y),(a[0]+21+o,f),(a[0]-21+o,f)]);poe(g,m,'tecido',.72-(xx-a[0])*.01+on)
    elif v=='f': m=poli([(a[0]-16,y+4),(a[0]+16,y+4),(a[0]+27+o,f),(a[0]-27+o,f)]);poe(g,m,'tecido',.42+on)
    else:
        k=6*abs(sin(ph)) if anda(r) else 0;x=a[0]-5;m=poli([(x-3,y-1),(x+5,y-1),(x-2,y+22),(x-6-k*.4,f),(x-22-k,f-1),(x-13,y+18)]);poe(g,m,'tecido',.66-(xx-x)*.005+on)
    return g
def posta(img,r,c):
    """leva uma imagem feita na âncora padrão para o quadro (r,c)"""
    v=viste(r,c);a=ancora(r,c);s=img if v!='e' else img[:,::-1];x=X0 if v!='e' else W-1-X0
    o=np.zeros_like(img);dx,dy=a[0]-x,a[1]-Y0;ys,xs=np.where(s[...,3]>0);Y,X=ys+dy,xs+dx;k=(Y>=0)&(Y<H)&(X>=0)&(X<W);o[Y[k],X[k]]=s[ys[k],xs[k]];return o
