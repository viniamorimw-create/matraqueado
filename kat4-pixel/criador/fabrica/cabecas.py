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
    if linha:
        e=ndi.binary_dilation(m)&~m;img[e]=OUT+(255,)
    pal=np.array(R[ra]);n=len(pal);i=np.clip(np.digitize(np.broadcast_to(t,(H,W)),np.linspace(.38,.94,n-1)),0,n-1);img[m]=np.dstack([pal[i],np.full((H,W),255)])[m]
fp=np.clip(FIOS,-1.6,1.6)*.06
def pontas(nx,ny,n,amp,fase=0.,vies=1.):
    """tufos de pelo: dentes de serra na borda"""
    th=np.arctan2(ny,nx);s=((th*n/(2*pi)+fase)%1);return amp*(1-np.abs(2*s**vies-1))
# ---------- cabeça ----------
X0,Y0=CX,67
def fundo(v): return (X0,Y0)
def marca(tipo,X,Y,v):
    """máscaras desenhadas em coordenadas da cabeça: {rampa: máscara}"""
    F=np.zeros((H,W),bool);m={}
    w=FIOS*.9
    if v=='f':
        foc=(np.hypot(X/13.5,(Y+6)/8.5)<1+w*.05)|((np.abs(X)<20-abs(0))&(Y>-10+np.abs(X)*.02+w)&(Y<2)&(np.abs(X)>8)) 
        faixa=(np.abs(X)<np.clip((Y+33)*.24,0,3.6))&(Y<-9)
        if tipo in('focinho','tigre','pinta','mascara','raposa','lobo','leao','salsicha'): m['claro']=np.hypot(X/10.5,(Y+6.5)/7.5)<1+w*.04
        if tipo in('bicolor','tricolor'): m['claro']=foc|faixa
        if tipo in('raposa','lobo'): m['claro']|=(np.hypot((np.abs(X)-15)/9,(Y+8)/8)<1+w*.05)
        if tipo=='lobo': m['claro']|=np.hypot((np.abs(X)-9)/4,(Y+26)/2.3)<1
        if tipo=='mascara': m['claro']|=(np.hypot((np.abs(X)-14)/10,(Y+10)/8)<1+w*.05)|(np.hypot((np.abs(X)-10)/10.5,(Y+20)/9)<1)&(Y<-16);m['mancha']=(np.hypot((np.abs(X)-11.5)/9.6,(Y+17.5)/6.6)<1+w*.03)&(np.abs(X)>2.2)
        if tipo=='panda': m['mancha']=np.hypot((np.abs(X)-10.5)/7,(Y+17.5)/8)<1+w*.03
        if tipo=='siames': m['mancha']=np.hypot(X/13,(Y+13)/12.5)<1+w*.06
        if tipo=='tigre': m['mancha']=((np.abs(X)<1.1)|(np.abs(np.abs(X)-5)<1.1))&(Y<-27+np.abs(X)*.5)|(np.abs(X)>14)&(((Y+np.abs(X)*.35+1.5)%5.5)<1.9)&(Y>-26)&(Y<-4)
        if tipo=='pinta': m['mancha']=rosetas(X,Y)&(np.hypot(X/11.5,(Y+7)/9)>1)&(np.hypot((np.abs(X)-10)/7,(Y+19)/7)>1)
        if tipo=='tricolor': m['mancha']=(X<-3+w)&(Y<-15+w)&~m['claro'];m['tecido3']=F
        if tipo=='salsicha': m['claro']=(np.hypot(X/9.5,(Y+6)/7)<1)|(np.hypot((np.abs(X)-9)/2.6,(Y+26)/1.9)<1)
        if tipo=='coruja': m['claro']=(np.hypot((np.abs(X)-10)/10.5,(Y+17)/11)<1+w*.03);m['mancha']=(np.hypot((np.abs(X)-10)/12,(Y+17)/12.5)<1)&~m['claro']
        if tipo=='capivara': m['mancha']=np.hypot(X/9.5,(Y+7)/7)<1+w*.05
    elif v=='c':
        if tipo in('focinho','bicolor','tricolor','raposa','lobo','mascara'): m['claro']=(Y>-7+w*1.5)
        if tipo=='tigre': m['mancha']=((np.abs(X)<1.2)|(np.abs(np.abs(X)-6)<1.2))&(Y<-16+np.abs(X))|(np.abs(X)>12)&(((Y+np.abs(X)*.35+1.5)%5.5)<1.9)
        if tipo=='pinta': m['mancha']=rosetas(X,Y)
        if tipo=='tricolor': m['mancha']=(X>1+w*1.5)&(Y<-9+w)
        if tipo=='coruja': m['mancha']=((Y*1.+(np.floor(X/3)%2)*3)%6<1.6)
    else:
        if tipo in('focinho','tigre','pinta','leao'): m['claro']=(np.hypot((X-16)/9.5,(Y+7.5)/7)<1+w*.04)
        if tipo in('bicolor','tricolor'): m['claro']=(np.hypot((X-14)/12,(Y+7)/8)<1+w*.04)|(Y>-8+w)|(X>17.5)&(Y>-28)
        if tipo in('raposa','lobo'): m['claro']=(np.hypot((X-12)/14,(Y+6.5)/7.5)<1+w*.05)
        if tipo=='lobo': m['claro']|=np.hypot((X-13)/4,(Y+26)/2.2)<1
        if tipo=='mascara': m['claro']=(np.hypot((X-10)/16,(Y+8)/8.5)<1+w*.05)|(np.hypot((X-12)/11,(Y+20)/8)<1);m['mancha']=(np.hypot((X-11)/10.5,(Y+17)/6.3)<1+w*.03)
        if tipo=='panda': m['mancha']=np.hypot((X-13)/6.5,(Y+17)/7.5)<1
        if tipo=='siames': m['mancha']=np.hypot((X-17)/12,(Y+13)/12)<1+w*.06
        if tipo=='tigre': m['mancha']=(X<2)&(((Y-X*.35)%5.5)<1.9)&(Y>-25)&(Y<-4)|(Y<-26)&((X%5)<1.8)
        if tipo=='pinta': m['mancha']=rosetas(X,Y)&(np.hypot((X-16)/11,(Y+8)/9)>1)&(np.hypot((X-13)/6,(Y+18)/6.5)>1)
        if tipo=='tricolor': m['mancha']=(X<2+w)&(Y<-12+w)
        if tipo=='salsicha': m['claro']=(np.hypot((X-17)/9,(Y+5.5)/5.5)<1)|(np.hypot((X-14)/2.6,(Y+26)/1.9)<1)
        if tipo=='coruja': m['claro']=(np.hypot((X-12)/9,(Y+17)/11)<1+w*.03);m['mancha']=(np.hypot((X-12)/10.5,(Y+17)/12.5)<1)&~m['claro']
        if tipo=='capivara': m['mancha']=np.hypot((X-18)/7.5,(Y+8)/7)<1+w*.05
    m.pop('tecido3',None);return m
def rosetas(X,Y):
    l=np.floor((Y+60)/7);a=(X+60+(l%2)*4)%8-4;b=(Y+60)%7-3.5;d=np.hypot(a*.95,b*1.05);return (d<2.7)&(d>1.25)|(d<2.7)&(d>.4)&(a>0)&(b>0)
def orelha(img,tipo,v,lado,cor,mk,t2='rosa',longe=False):
    """lado: -1 esquerda, 1 direita; no perfil: 1 = perto, -1 = longe"""
    L=lado;dentro='claro' if t2=='claro' else t2
    if v in 'fc':
        P=lambda pts:[(X0+L*x,Y0+y) for x,y in pts]
        if tipo in('pontuda','raposa','guara','lobo'):
            h={'pontuda':-50,'raposa':-53,'guara':-58,'lobo':-50}[tipo];w={'pontuda':0,'raposa':1,'guara':2.5,'lobo':-1}[tipo]
            ext=P([(5,-34),(8,-38),(13,(h-42)/2),(18+w*.6,h),(21+w,h+4),(23+w*.8,-38),(22,-24),(10,-28)]);m=poli(ext)
            poe(img,m,cor,.66-(xx-X0)*L*.006+fp+(L<0)*.08);
            if mk: poe(img,m&(yy<Y0+h+9+FIOS),mk,.6+fp,False)
            if v=='f':
                it=P([(12.5,-35),(14,-40),(18+w*.6,h+6),(20+w*.6,-41),(19.5,-33),(16,-29)]);mi=poli(it);poe(img,mi,dentro,.62+fp,False);poe(img,mi&((xx-X0)*L<16.2+FIOS*.8)&(yy>Y0-43),'claro',.72+fp*1.5,False)
        elif tipo in('redonda','rato'):
            r=(8,7.6) if tipo=='redonda' else (12,11.5);cx,cy=(17,-35) if tipo=='redonda' else (20,-37);d,nx,ny=el(X0+L*cx,Y0+cy,*r);poe(img,d<1+FIOS*.03,mk or cor,tom(nx,ny)+fp)
            if v=='f': d,nx,ny=el(X0+L*(cx-.3),Y0+cy+1,r[0]*.58,r[1]*.58);poe(img,d<1,dentro,.6-ny*.15+fp,False)
        elif tipo=='mini':
            d,nx,ny=el(X0+L*15,Y0-36,4.6,4.8);poe(img,d<1,mk or cor,tom(nx,ny)+fp)
            if v=='f': d,nx,ny=el(X0+L*15,Y0-35.5,2.2,2.6);poe(img,d<1,'mancha',.4,False)
        elif tipo in('caida','salsicha'):
            pts=[(13,-34),(21,-31),(25,-17)] if tipo=='caida' else [(13,-34),(22,-30),(26,-9)];rs=[4,6.5,6.2] if tipo=='caida' else [4,6.8,7.6]
            p=capsula([(X0+L*a,Y0+b) for a,b in pts],rs,'o');poe(img,p.m,mk or cor,p.t-.03+fp)
        elif tipo=='meia':
            m=poli(P([(7,-32),(11,-41),(19,-43),(22,-30)]));poe(img,m,cor,.6+fp)
            m=poli(P([(11,-43),(20,-44),(27,-36),(25,-30),(17,-36)]));poe(img,m,mk or cor,.78-(yy-Y0+44)*.02+fp)
        elif tipo=='longa':
            p=capsula([(X0+L*8,Y0-34),(X0+L*10.5,Y0-48),(X0+L*13.5,Y0-58)],[5,6.3,4],'o');poe(img,p.m,cor,p.t+fp)
            if v=='f': q=capsula([(X0+L*8.6,Y0-37),(X0+L*10.7,Y0-48),(X0+L*13,Y0-56)],[2,3,1.4],'o');poe(img,q.m,'rosa',.66+fp,False)
        elif tipo=='penacho':
            m=poli(P([(9,-34),(15,-38),(23,-47),(23,-38),(20,-28)]));poe(img,m,cor,.62+fp)
    else:
        bx=0 if not longe else 11;P=lambda pts:[(X0+bx+x,Y0+y) for x,y in pts];esc=.14*longe
        if tipo in('pontuda','raposa','guara','lobo'):
            h={'pontuda':-50,'raposa':-53,'guara':-58,'lobo':-50}[tipo]+(1 if longe else 0)
            ext=P([(-10,-24),(-9,-37),(-3,h+4),(1,h),(4,h+5),(6,-38),(5,-29)]);m=poli(ext);poe(img,m,cor,.64-(xx-X0-bx)*.012+fp-esc)
            if mk: poe(img,m&(yy<Y0+h+9+FIOS),mk,.6+fp-esc,False)
            if not longe: mi=poli(P([(-4,-29),(-4,-38),(0,h+6),(2.5,-41),(2.5,-33)]));poe(img,mi,dentro,.6+fp,False);poe(img,mi&(xx-X0>-1.5+FIOS*.7)&(yy>Y0-42),'claro',.7+fp,False)
        elif tipo in('redonda','rato'):
            r=(7,7.8) if tipo=='redonda' else (9.5,11.5);cy=-35 if tipo=='redonda' else -38;d,nx,ny=el(X0+bx-4,Y0+cy,*r);poe(img,d<1+FIOS*.03,mk or cor,tom(nx,ny)+fp-esc)
            if not longe: d,nx,ny=el(X0-3,Y0+cy+1,r[0]*.55,r[1]*.58);poe(img,d<1,dentro,.6-ny*.15+fp,False)
        elif tipo=='mini':
            d,nx,ny=el(X0+bx*.6-5,Y0-36,4.2,4.8);poe(img,d<1,mk or cor,tom(nx,ny)+fp-esc)
            if not longe: d,nx,ny=el(X0-4.6,Y0-35.5,1.9,2.6);poe(img,d<1,'mancha',.4,False)
        elif tipo in('caida','salsicha'):
            if longe: return
            pts=[(-2,-33),(-6,-27),(-7,-15)] if tipo=='caida' else [(-2,-33),(-6,-26),(-7,-8)];rs=[4,6.6,6.6] if tipo=='caida' else [4,7,8]
            p=capsula([(X0+a,Y0+b) for a,b in pts],rs,'o');poe(img,p.m,mk or cor,p.t-.05+fp)
        elif tipo=='meia':
            m=poli(P([(-8,-29),(-7,-40),(0,-44),(5,-33)]));poe(img,m,cor,.58+fp-esc)
            m=poli(P([(-6,-43),(2,-45),(9,-36),(6,-31),(0,-37)]));poe(img,m,mk or cor,.78-(yy-Y0+44)*.02+fp-esc)
        elif tipo=='longa':
            p=capsula([(X0+bx*.5-3,Y0-34),(X0+bx*.5-5,Y0-48),(X0+bx*.5-9,Y0-58)],[5,6,4],'o');poe(img,p.m,cor,p.t+fp-esc)
            if not longe: q=capsula([(X0-2.4,Y0-37),(X0-4.2,Y0-48),(X0-8,Y0-56)],[1.8,2.8,1.3],'o');poe(img,q.m,'rosa',.66+fp,False)
        elif tipo=='penacho':
            m=poli(P([(-8,-28),(-6,-38),(-9,-47),(1,-39),(4,-30)]));poe(img,m,cor,.62+fp-esc)
def cabeca(v,orel='pontuda',mk='focinho',foc='gato',tufo=3.2,juba=False,orm=None,larg=1.,nariz='rosa',dent='rosa'):
    img=np.zeros((H,W,4),np.uint8);X,Y=xx-X0,yy-Y0;atras=orel not in('caida','salsicha')
    if juba:
        d,nx,ny=el(X0-(3 if v=='d' else 0),Y0-18,27.5,24.5);poe(img,d<1-pontas(nx,ny,17,.13)+.03,'mancha',tom(nx,ny)*.9+.1+fp*1.6)
    if v=='d':
        if atras: orelha(img,orel,v,-1,'pelo',orm,dent,True)
        c,rx,ry=(0,-18.3),20.5*larg,17.6
        d,nx,ny=el(X0+c[0],Y0+c[1],rx,ry);lado=np.clip(-nx+.15,0,1);ser=pontas(nx,ny,15,tufo/20)*lado
        m=(d<1+ser-.02)
        ml={'gato':(15,-8,7.5,6.5),'cao':(17.5,-8.5,9.5,6.6),'longo':(19.5,-8.5,13,5.8),'fino':(18,-8.5,11.5,5.8),'urso':(16.5,-8.5,8.5,7),'quadrado':(15.5,-9,11.5,9),'bico':(0,0,.1,.1)}[foc]
        d2,n2,m2=el(X0+ml[0],Y0+ml[1],ml[2],ml[3]);f=d2<1;tudo=m|f
        t=np.where(f&~m,tom(n2,m2),tom(nx*.84,ny*.74))+fp+.05;poe(img,tudo,'pelo',t)
        M=marca(mk,X,Y,v)
        for ra,q in M.items(): poe(img,q&tudo,ra,np.where(f,tom(n2*.8,m2*.8),t)+.06*(ra=='claro')+fp*.5,False)
        px=ml[0]+ml[2]
        if foc=='bico':
            b=poli([(X0+19,Y0-20),(X0+26,Y0-15),(X0+24.5,Y0-9),(X0+18,Y0-10)]);poe(img,b,'metal',.9-(yy-Y0+20)*.05)
        else:
            nr=ndi.binary_opening(el(X0+px-1,Y0+ml[1]-ml[3]*.45,3.1,2.7)[0]<1);poe(img,nr,nariz,.8-(yy-Y0-ml[1]+6)*.12)
            for i in range(7): # boca
                a,b=int(X0+px-4-i),int(round(Y0+ml[1]+ml[3]*.42+(.9 if i in(1,2,3,4) else 0)-(1.2 if i>5 else 0)));
                if tudo[b,a]: img[b,a]=OUT+(255,)
        orelha(img,orel,v,1,'pelo',orm,dent,False)
        return img
    if atras:
        for L in(-1,1): orelha(img,orel,v,L,'pelo',orm,dent)
    rx,ry=23.2*larg,17.8;cy=-18.2;d,nx,ny=el(X0,Y0+cy,rx,ry);lados=np.clip(np.abs(nx)*1.5-.35,0,1)*(ny>-.75)
    # bochechas
    d3,n3,m3=el(X0,Y0-11.5,24*larg,11.3);ser=pontas(nx,ny,18,tufo/22,.25)*lados
    m=(d<1+ser-.02)|(d3<1+pontas(n3,m3,16,tufo/22,.25)*lados-.02);m&=Y<=0
    t=tom(nx*.82,ny*.72)+fp+.05;poe(img,m,'pelo',t)
    for ra,q in marca(mk,X,Y,v).items(): poe(img,q&m,ra,t+(.28 if v=='c' else .2)*(ra=='claro')*np.clip(Y/-Y0*0+1,0,1),False)
    if v=='f':
        if foc=='bico': b=poli([(X0-4,Y0-16),(X0+4,Y0-16),(X0+2.5,Y0-9),(X0,Y0-5.5),(X0-2.5,Y0-9)]);poe(img,b,'metal',.88-(yy-Y0+16)*.05)
        else:
            sz={'gato':(0,0),'cao':(1,1),'longo':(.5,1.5),'fino':(0,1),'urso':(1.5,1),'quadrado':(4,2)}[foc]
            if foc in('cao','longo','urso','quadrado','fino'):
                d4,n4,m4=el(X0,Y0-7.6,9.5+sz[0]*1.6,6.8+sz[1]*.5);q=(d4<1)&m;cor='mancha' if mk=='capivara' else ('claro' if mk not in('liso','siames') else ('mancha' if mk=='siames' else 'pelo'));poe(img,q,cor,tom(n4*.85,m4*.85)+.05+fp,False)
                ar=(d4<1.12)&(d4>=1)&m&(Y<-9);poe(img,ar,cor if cor!='claro' else 'pelo',.3,False)
            ny_=-12.5-sz[1];nr=el(X0,Y0+ny_,3.6+sz[0]*.8,2.5+sz[1]*.35)[0]<1;nr&=~((np.abs(X)>2.2+sz[0]*.6)&(Y>ny_+1));poe(img,nr,nariz,.85-(Y-ny_+2.5)*.13)
            yb=int(round(Y0+ny_+3.2+sz[1]*.3))
            for q in range(2+(sz[1]>0)): img[yb+q,X0]=OUT+(255,)
            yb+=2+(sz[1]>0)
            for a,b in ((1,0),(2,1),(3,1),(4,1),(5,0),(6,-1)):
                for L in(-1,1): img[yb+b-1,X0+L*a]=OUT+(255,)
    if not atras:
        for L in(-1,1): orelha(img,orel,v,L,'pelo',orm,dent)
    return img
ESP={
'gato':('Gato',dict()),
'gato_bicolor':('Gato bicolor',dict(mk='bicolor')),
'gato_tricolor':('Gato tricolor',dict(mk='tricolor')),
'gato_tigrado':('Gato tigrado',dict(mk='tigre')),
'gato_siames':('Gato siamês',dict(mk='siames',orm='mancha',tufo=1.2)),
'gato_liso':('Gato liso',dict(mk='liso',tufo=1.5)),
'cachorro':('Cachorro',dict(orel='caida',foc='cao',mk='focinho',tufo=.8,nariz='mancha',orm='mancha')),
'salsicha':('Cachorro salsicha',dict(orel='salsicha',foc='longo',mk='salsicha',tufo=0,nariz='mancha',larg=.93)),
'viralata':('Vira-lata',dict(orel='meia',foc='cao',mk='focinho',tufo=1.5,nariz='mancha')),
'lobo':('Lobo',dict(orel='lobo',foc='cao',mk='lobo',tufo=4,nariz='mancha',dent='claro')),
'guara':('Lobo-guará',dict(orel='guara',foc='fino',mk='raposa',tufo=2,nariz='mancha',dent='claro')),
'raposa':('Raposa',dict(orel='raposa',foc='fino',mk='raposa',tufo=3,nariz='mancha',orm='mancha',dent='claro')),
'guaxinim':('Guaxinim',dict(orel='lobo',foc='fino',mk='mascara',tufo=3.5,nariz='mancha',dent='claro')),
'onca':('Onça',dict(orel='redonda',foc='gato',mk='pinta',tufo=1)),
'leao':('Leão',dict(orel='redonda',foc='gato',mk='leao',tufo=0,juba=True)),
'urso':('Urso',dict(orel='redonda',foc='urso',mk='focinho',tufo=1.8,nariz='mancha')),
'panda':('Panda',dict(orel='redonda',foc='urso',mk='panda',orm='mancha',tufo=1,nariz='mancha')),
'coelho':('Coelho',dict(orel='longa',foc='gato',mk='focinho',tufo=1)),
'rato':('Rato',dict(orel='rato',foc='fino',mk='focinho',tufo=.8,larg=.92)),
'capivara':('Capivara',dict(orel='mini',foc='quadrado',mk='capivara',tufo=.6,nariz='mancha',larg=.95)),
'coruja':('Coruja',dict(orel='penacho',foc='bico',mk='coruja',tufo=1.5)),
}
# ---------- olhos ----------
def _esp(l): return [s[::-1] for s in l]
def _q(t): return t.split()
_v="..........."
OF={
'normal':_q("...#####... .#########. ##WdddddW## #WWd###dWW# #WdWW##IdW# #WIWW##IIW# #WI####IiW# .WWIIiiiWW. ..WWiiiWW.. ...#####..."),
'triste':_q("##......... #####...... ########... .########## .#dd###dW## .WdWW##IWW# .WI####IWW. ..WIIiiWW.. ...#####... ..........."),
'bravo':_q(".........## ......##### ...######## ##########. ##WdWW#dW#. #WWI###IW.. .WWI##iIW.. ..WWiiiW... ...#####... ..........."),
'sono':_q("........... ........... ........... .#########. #PPPPPPPPP# ########### #WWdWW#IWW# .WWI###iWW. ...#####... ..........."),
'feliz':_q("........... ........... ........... ...#####... .#########. ###.....### ##.......## #.........# ........... ..........."),
'surpreso':_q("...#####... .##WWWWW##. #WWWWWWWWW# #WWWdddWWW# #WWdWW#dWW# #WWdW##IWW# #WWWIIiWWW# #WWWWWWWWW# .##WWWWW##. ...#####..."),
'piscada':None}
OP={
'normal':_q(".#####.. #WddW##. #Wd##d#. #WdW##W# #WIW#IW# #WI##iW# .WWIiW#. ..####.."),
'bravo':_q("####.... ######.. ######## .Wd##dW# .WdW#IW# .WI##iW. ..WIiW.. ...##..."),
'triste':_q(".....### ..###### ######## #Wd##dW. #WdW#IW. .WI##iW. ..WIiW.. ...##..."),
'sono':_q("........ ........ .######. #PPPPPP# ######## #WdW#IW# .WI#iW.. ..####.."),
'feliz':_q("........ ........ ..####.. .######. ##....## #......# ........ ........"),
'surpreso':_q(".######. #WWWWWW# #WWddWW# #WdW#dW# #WdW#IW# #WWIiWW# #WWWWWW# .######.")}
NO={'normal':'Normais','bravo':'Bravos','triste':'Tristes','sono':'Sonolentos','feliz':'Felizes','surpreso':'Surpresos','piscada':'Piscadinha'}
KC={'#':OUT,'W':(255,250,240),'d':R['olho'][0],'I':R['olho'][1],'i':R['olho'][2],'P':R['pelo'][1]}
def olhos(tipo,v):
    img=np.zeros((H,W,4),np.uint8)
    if v=='c': return img
    def bota(l,x,y):
        for j,s in enumerate(l):
            for i,ch in enumerate(s):
                if ch!='.': img[y+j,x+i]=KC[ch]+(255,)
    if v=='f':
        d=OF['normal' if tipo=='piscada' else tipo];e=OF['feliz' if tipo=='piscada' else tipo]
        # o reflexo fica sempre do mesmo lado
        bota(d,X0+5,Y0-25);bota(_esp(e),X0-15,Y0-25)
    else: bota(OP['feliz' if tipo=='piscada' else tipo],X0+7,Y0-24)
    return img
# ---------- caudas ----------
def cauda(tipo,r,c):
    v=viste(r,c);img=np.zeros((H,W,4),np.uint8);
    if v=='e': return cauda(tipo,2 if r<4 else r,c if r<4 else 2)[:,::-1]
    b=round(cos(2*passo(c))) if r<4 else 0;ph=passo(c) if r<4 else 0;sw=lambda k:2.2*sin(ph-k*1.1)*k if r<4 else 0;s=r==5
    prof={'fina':([2.6,2.8,2.8,2.4],1.0),'felpuda':([3.4,7.6,9.6,3.6],1),'leao':([2.2,2.2,2.2,2],1.05),'curta':([4,5.4,4],.3),'pompom':([6,6.2],.12),'media':([3,4.6,5,2.6],.8),'pena':([3.5,5.5,7],.45),'toco':([3.4,3.2],.16),'salsicha':([3.2,2.8,1.4],.72)}
    base,lon={'fina':'fina','siames':'fina','tigrada':'media','media':'media','felpuda':'felpuda','raposa':'felpuda','anelada':'felpuda','lobo':'felpuda','leao':'leao','pinta':'fina','curta':'curta','pompom':'pompom','pena':'pena','toco':'toco','salsicha':'salsicha'}[tipo],0
    rs,cm=prof[base];
    if v in'fc': cur=[(0,0),(-13,3),(-24,10),(-29,22)] if not s else [(0,2),(-14,8),(-24,17),(-28,30)];ox,oy=CX-3,(99 if v=='f' else 98)+b-(1 if s else 0)
    else: cur=[(0,0),(-11,-1),(-21,6),(-27,18)] if not s else [(0,2),(-8,8),(-13,18),(-16,30)];ox,oy=(53 if not s else 48),99+b-(2 if s else 0)
    if base in('pompom','toco','curta','pena') and v in'f': ox-=9
    if base=='fina' or base=='leao': cur=cur[:3]+[(cur[3][0]-3,cur[3][1]-4),(cur[3][0]-9,cur[3][1]-3)] if not s else cur+[(cur[3][0]-6,cur[3][1]+3)]
    # amostra a curva no comprimento pedido
    C=np.array(cur,float)*(1.14 if not s else 1.0);D=np.r_[0,np.cumsum(np.hypot(*np.diff(C,axis=0).T))];n=14;q=np.linspace(0,D[-1]*min(cm,1),n);px=np.interp(q,D,C[:,0]);py=np.interp(q,D,C[:,1])
    px=ndi.gaussian_filter1d(px,1.1,mode='nearest');py=ndi.gaussian_filter1d(py,1.1,mode='nearest');k=q/D[-1]
    pts=[(ox+a+sw(z),oy+e-abs(sw(z))*.15) for a,e,z in zip(px,py,k)];rr=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(rs)),rs)
    p=capsula(pts,list(rr),'cauda');m=p.m
    if base in('felpuda','media','pena'):
        dente=((p.u*(7 if base!='pena' else 4)+np.sign(p.v)*.25)%1);m=p.d<=-1+2.6*(1-dente)*np.clip(p.u*3,0,1)*(base!='media')+1.0
    t=p.t+fp*1.4;poe(img,m,'pelo',t)
    u=p.u+np.abs(p.v)*.03+FIOS*.012
    if tipo=='raposa': poe(img,m&(u>.72),'claro',t+.05,False)
    if tipo=='lobo': poe(img,m&(u>.8),'mancha',t,False)
    if tipo=='anelada': poe(img,m&((u*5.2)%1<.45)&(u>.12),'mancha',t,False);poe(img,m&(u>.9),'mancha',t,False)
    if tipo=='tigrada': poe(img,m&((u*6)%1<.38)&(u>.1),'mancha',t,False)
    if tipo=='siames': poe(img,m&(u>.25),'mancha',t,False)
    if tipo=='pinta': poe(img,m&((u*9)%1<.4)&(u>.1),'mancha',t,False)
    if tipo=='pena': poe(img,m&((u*4)%1<.35),'mancha',t,False)
    if tipo=='leao':
        a,e=pts[-1];d,nx,ny=el(a-1,e,5.4,4.6);poe(img,d<1+pontas(nx,ny,7,.25),'mancha',tom(nx,ny)+fp)
    return img
CAU={'fina':'Cauda fina','media':'Cauda média','felpuda':'Cauda felpuda','tigrada':'Cauda tigrada','siames':'Cauda de ponta escura','raposa':'Cauda de raposa','lobo':'Cauda de lobo','anelada':'Cauda anelada','leao':'Cauda de leão','pinta':'Cauda pintada','salsicha':'Cauda de salsicha','curta':'Cauda curta','toco':'Toquinho','pompom':'Pompom','pena':'Cauda de penas'}
