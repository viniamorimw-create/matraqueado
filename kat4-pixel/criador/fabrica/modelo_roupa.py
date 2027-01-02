"""Jaqueta, calça e bota da prancha do Purim (arte_origem/11), separadas por membro. O que braço, mão, lenço e cauda
escondem é preenchido com o próprio material da prancha."""
from arte import *
from modelo import REF
from PIL import ImageDraw
# coordenadas lidas na ampliação 1,5x de três recortes da folha
OX={'f':60,'c':620-400,'d':1140-800}
def fo(v,x,y): return x/1.5+OX[v],y/1.5+250
CX_={'f':275,'c':795.3,'d':1336.7};SC=.175
def tela(v,x,y): sx,sy=fo(v,x,y);return 57+(sx-CX_[v])*SC,143-(697-sy)*SC
def mas(v,pts,esp=None):
    if esp: pts=[(2*esp-x,y) for x,y in pts]
    im=Image.new('L',(REF.shape[1],REF.shape[0]));ImageDraw.Draw(im).polygon([fo(v,x,y) for x,y in pts],fill=1);return np.array(im)>0
R_=REF.astype(np.uint8);FU=(REF[...,0]>150)&(REF[...,2]>150)&(REF[...,1]<REF[...,0]*.55)|(np.abs(REF[...,0]-REF[...,2])<34)&(REF[...,0]-REF[...,1]>70)
VM=(REF[...,0]>92)&(REF[...,1]<78)&(REF[...,2]<80)&(REF[...,0]>REF[...,1]*1.75)&(REF[...,0]>REF[...,2]*1.7)
def copia(img,m,v,dx=0,dy=0,esp=None):
    "preenche m copiando a folha deslocada (ou espelhada em torno de x=esp)"
    ys,xs=np.where(m);sx=(2*fo(v,esp,0)[0]-xs if esp else xs+dx/1.5);img[ys,xs]=img[np.rint(ys+dy/1.5).astype(int),np.rint(sx).astype(int)]
def tira_(img,m,v):
    "recorta a parte, reduz e põe no lugar dela na célula"
    q_=img.astype(int);m=m&~((q_[...,0]>105)&(q_[...,2]>95)&(q_[...,1]<q_[...,0]*.55)&(q_[...,2]>q_[...,1]*1.5));ys,xs=np.where(m);a,b,c,d=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    # cada pixel do jogo = bloco da folha: cobertura por maioria, cor por maioria (sem média que borra)
    o=np.zeros((H,W,4),np.uint8);p=img.astype(int);L=p.sum(-1)
    for y in range(60,H):
        y0=697-(143-y+.5)/SC;y1=y0+1/SC
        for x in range(W):
            x0=CX_[v]+(x-.5-57)/SC;x1=x0+1/SC;s=(slice(max(int(round(y0)),0),max(int(round(y1)),0)),slice(int(round(x0)),int(round(x1))));k=m[s]
            if k.size==0 or k.mean()<.5: continue
            q=p[s][k];e=q.sum(1)<78
            if e.mean()>.42: o[y,x]=(*OUT,255);continue
            q=q[~e] if (~e).any() else q;md=np.median(q,0);o[y,x,:3]=q[np.abs(q-md).sum(1).argmin()];o[y,x,3]=255
    return limpa_mag(o)
def limpa_mag(o):
    "resto do fundo magenta que sobrou num canto: pega a cor do vizinho"
    q=o[...,:3].astype(int);z=(o[...,3]>0)&(q[...,2]>q[...,1]*1.35+8)&(q[...,0]>q[...,1]*1.35+8)
    if z.any(): ix=ndi.distance_transform_edt(z|(o[...,3]==0),return_distances=False,return_indices=True);o[z]=o[ix[0],ix[1]][z]
    return o
def curva(o,y0,frente,costas):
    "tronco de perfil deixa de ser placa: peito e escápula avançam, a cintura fica"
    n=o.copy()
    for y in range(H):
        x=np.where(o[y,:,3]>0)[0]
        if len(x)<8: continue
        a,b=x.min(),x.max();g=lambda c,l:np.exp(-((y-c)/l)**2);da,db=costas*g(y0+14,8),frente*g(y0+17,9);c=(a+b)/2;X=np.arange(W);s=np.where(X<c,c-(c-X)*(c-a+.5)/(c-a+.5+da),c+(X-c)*(b-c+.5)/(b-c+.5+db));n[y]=o[y,np.clip(np.rint(s).astype(int),0,W-1)]
    return n
def sola(o,n=2):
    "borracha: faixa mais escura que o couro, com a emenda clara em cima"
    o=o.copy();m=o[...,3]>0;yb=np.where(m.any(1))[0].max();L=o[...,:3].astype(int).sum(-1)
    for y in range(yb-n-1,yb):
        k=m[y]&((L[y]>78)|(y>yb-n-1));bd=k&np.r_[False,m[y][:-1]]&np.r_[m[y][1:],False]
        o[y,bd,:3]=(150,96,58) if y==yb-n-1 else (52,40,38)
    return o
def valor(o,k): o=o.copy();c=(o[...,3]>0)&(o[...,:3].astype(int).sum(-1)>=78);o[c,:3]=np.clip(o[c,:3]*np.array(k),0,255).astype(np.uint8);return o
@lru_cache(None)
def purim():
    D={};E=lambda pts,c:[(2*c-x,y) for x,y in pts]
    # ---------- frente
    v='f';im=R_.copy();c=325
    man=[(222,92),(205,88),(165,120),(128,224),(98,230),(98,294),(120,301),(200,301),(206,236),(212,200),(216,150)];per=[(203,333),(325,333),(325,400),(317,490),(317,537),(197,537),(197,490),(205,430)];bot=[(214,537),(302,537),(307,672),(180,674),(182,620),(214,590)]
    tor=[(168,52),(186,22),(464,22),(482,52),(478,96),(438,100),(446,338),(203,338),(212,100),(172,94)]
    t=mas(v,tor);pano=mas(v,[(240,18),(410,18),(396,62),(376,112),(352,160),(327,192),(323,192),(298,160),(274,112),(254,62)]);ys,xs=np.where(pano);alvo=250+(200+((ys-250)*1.5)%62)/1.5;im[ys,xs]=R_[np.rint(alvo).astype(int),np.clip(xs,fo(v,292,0)[0],fo(v,358,0)[0]).astype(int)]
    bo=pano&~ndi.binary_erosion(pano,iterations=5)&mas(v,[(200,56),(450,56),(450,186),(200,186)]);im[pano]=(im[pano]*.93).astype(np.uint8);im[bo]=(38,20,18)
    nk=mas(v,[(262,20),(388,20),(366,46),(325,58),(284,46)]);im[nk]=(38,20,18)
    P=dict(bE=tira_(im,mas(v,man),v),bD=tira_(im,mas(v,man,c),v),tr=tira_(im,t,v),pE=tira_(im,mas(v,per),v),pD=tira_(im,mas(v,per,c),v),fE=tira_(im,mas(v,bot),v),fD=tira_(im,mas(v,bot,c),v))
    T=lambda l:[tela(v,*q) for q in l]
    def oss(v,c): 
        T=lambda l:[tela(v,*q) for q in l];k=c-325
        e=dict(bE=T([(198+k,108),(166+k,190),(150+k,288)]),pE=T([(264+k,340),(258+k,440),(256+k,530)]),tr=T([(325+k,38),(325+k,326)]),fE=tela(v,243+k,632));return esp(e)
    P['ossos']=oss(v,325);D['f']=P
    # ---------- costas
    v='c';c=863;im=R_.copy();cau=mas(v,[(735,330),(790,268),(830,256),(880,262),(898,300),(900,420),(862,480),(640,610),(620,560)])
    dir_=cau&mas(v,[(863,240),(905,240),(905,700),(863,700)]);copia(im,dir_,v,dx=42);copia(im,mas(v,[(600,240),(863,240),(863,700),(600,700)])&(cau|mas(v,[(600,318),(863,318),(863,700),(600,700)])),v,esp=c)
    man=[(758,92),(740,86),(705,118),(668,226),(638,232),(638,294),(660,301),(742,301),(748,240),(756,200)];per=[(863,316),(984,316),(992,430),(992,537),(871,537),(871,490),(868,400)];bot=[(884,537),(974,537),(1000,612),(1000,674),(878,674),(880,600)];tor=[(714,78),(720,22),(1006,22),(1014,78),(976,92),(978,320),(748,320),(752,92)]
    D['c']=dict(bE=tira_(im,mas(v,man),v),bD=tira_(im,mas(v,man,c),v),tr=tira_(im,mas(v,tor),v),pD=tira_(im,mas(v,per),v),pE=tira_(im,mas(v,per,c),v),fD=tira_(im,mas(v,bot),v),fE=tira_(im,mas(v,bot,c),v),ossos=oss(v,863))
    # ---------- perfil direito
    v='d';im=R_.copy();bra=mas(v,[(1386,94),(1440,80),(1502,90),(1514,150),(1508,238),(1528,250),(1528,302),(1408,310),(1398,250),(1400,200)]);mao=mas(v,[(1400,296),(1535,296),(1535,380),(1500,392),(1420,386)])
    tor=mas(v,[(1356,66),(1380,26),(1516,22),(1566,70),(1604,140),(1620,210),(1608,338),(1530,338),(1386,333),(1372,300),(1384,240),(1386,100)])
    cob=(ndi.binary_dilation(bra,np.ones((3,3)))|mao)&tor&mas(v,[(1386,84),(1530,84),(1530,400),(1386,400)]);ys,xs=np.where(cob);px,py=fo('c',772,135);im[ys,xs]=R_[(py+(ys*1)%62).astype(int),(px+(xs*1)%50).astype(int)]
    im[cob&(xx_(cob)<fo(v,1420,0)[0])]=(im[cob&(xx_(cob)<fo(v,1420,0)[0])]*.72).astype(np.uint8)
    vm=tor&ndi.binary_dilation(VM&mas(v,[(1500,0),(1640,0),(1640,160),(1500,160)]),np.ones((5,5)));tor&=~vm
    per=mas(v,[(1392,330),(1584,334),(1578,400),(1548,482),(1550,542),(1400,542),(1400,488),(1414,470),(1398,400)]);h=per&ndi.binary_dilation(mao,np.ones((5,5)));copia(im,h,v,dx=6,dy=86);pass
    bot=mas(v,[(1414,542),(1532,542),(1542,594),(1604,618),(1608,674),(1592,687),(1402,684),(1402,640),(1416,590)])
    T=lambda l:[tela(v,*q) for q in l]
    D['d']=dict(b=tira_(R_,bra,v),tr=tira_(im,tor,v),p=tira_(im,per,v),f=tira_(im,bot,v),ossos=dict(b=T([(1450,112),(1455,198),(1464,290)]),p=T([(1486,338),(1478,440),(1474,534)]),tr=T([(1490,38),(1484,326)]),f=tela(v,1490,632)))
    for v in 'fcd':
        for k in D[v]:
            if k[0]=='f': D[v][k]=sola(valor(D[v][k],(1.12,1.0,.95)))
            elif k[0]=='p': D[v][k]=valor(D[v][k],(.70,.76,.90))   # calça mais escura e fria: separa da jaqueta, da bota e da cauda em cinza
    D['d']['tr']=curva(D['d']['tr'],60,2.4,2.2)
    return D
def xx_(m): return np.broadcast_to(np.arange(m.shape[1])[None],m.shape)
if __name__=='__main__':
    D=purim();o=Image.new('RGB',(115*7,100*3+110*2),(75,98,104))
    for j,v in enumerate('fcd'):
        for i,k in enumerate(z for z in('tr','bE','bD','b','pE','pD','p','fE','fD','f') if z in D[v]): q=Image.fromarray(D[v][k]).crop((0,58,115,146));o.paste(q,(i*115,j*100),q)
    for j,Q in enumerate((((4,0),(4,1),(4,2),(2,2),(2,6),(8,1),(5,0)),((0,2),(1,2),(5,2),(8,2),(9,3),(6,2),(4,3)))):
        for i,(r,c) in enumerate(Q):
            q=quadro_corpo('atletico',r,c)
            for l in('pes','baixo','cima'): q=sobre(q,arremate(quadro(D,l,r,c)))
            q=Image.fromarray(q).crop((0,40,115,146));o.paste(q,(i*115,300+j*110),q)
    o.resize((o.width*2,o.height*2),0).save('/tmp/w/p5/mr.png')
