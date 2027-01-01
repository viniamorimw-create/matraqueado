from rig import *
def over_(b,t):
    o=b.copy();m=t[...,3]>0;o[m]=t[m];return o
dob=np.clip(DOBRA,-1.5,1.5)*.03
Lt=41.;Lb=29.;Lp=34.
def estampa(p,tipo):
    """máscara da segunda cor, em coordenadas da própria parte (acompanha o movimento)"""
    k={'tronco':Lt,'braco':Lb,'perna':Lp,'saia':30}.get(p.nome,12);y=p.u*k+3;wv={'tronco':14,'braco':6,'perna':7,'saia':20}.get(p.nome,6);x=np.arcsin(np.clip(p.v,-1,1))/1.57*wv
    if tipo=='listra': return (y%7)<2.6
    if tipo=='xadrez': return ((y%8)<1.8)|((np.abs(x)+.5)%7<1.5)
    if tipo=='bolinha':
        l=np.floor(y/5.5);return np.hypot((x+(l%2)*3)%6-3,(y%5.5)-2.7)<1.35
    if tipo=='flor':
        l=np.floor(y/8);X=(x+(l%2)*4.5)%9-4.5;Y=y%8-4;return (np.hypot(X,Y)<2.5)&((np.abs(X)<.9)|(np.abs(Y)<.9))
    if tipo=='risca': return ((np.abs(x)+.5)%4.5<.9)
    return np.zeros((H,W),bool)
def pano(p,m=TD,ra='tecido',est=None,ra2='tecido2',dt=0.):
    x=[(m,ra,dob+dt)]
    if est: x.append((m&estampa(p,est),ra2,dob+dt))
    return x
def frente(v): return v=='f'
def centro(p,v,l): # faixa central do peito em px
    if v=='f': return np.abs(p.v)*14<l
    if v in'de': return p.v>1-(l/14)*.55
    return np.zeros((H,W),bool)
def decote(p,v,a=.16,l=.5):
    if v=='f': return p.u<a*(1-(p.v/l)**2)
    if v in'de': return (p.u<a*.7)&(p.v>.35)
    return p.u<.03
# ---- parte de cima ----
def cima(manga=.5,est=None,gola=None,abre=None,dentro='tecido2',punho=None,barra=None,bot=False,bolso=False,ra='tecido',fim=.99,extra=None,cava=False):
    def f(p,v,k):
        if p.nome=='tronco':
            m=(p.u<fim)&~(decote(p,v) if not abre and gola is None else np.zeros((H,W),bool))
            if cava: m&=~((np.abs(p.v)>.72)&(p.u<.28)) if v in'fc' else TD
            x=pano(p,m,ra,est)
            if abre:
                ab=centro(p,v,abre)&(p.u<fim);x+=[(ab,dentro,dob)]
                bd=(centro(p,v,abre+1.6)&~centro(p,v,abre))&(p.u<fim);x+=[(bd,ra,.2)]
            if gola=='camisa':
                g=(p.u<.13)&((np.abs(p.v)<.62) if v=='f' else TD);x.append((g,ra,.22))
                if v=='f': x.append(((np.abs(np.abs(p.v)*14-(1+p.u*36))<.8)&(p.u<.13),ra,-.6))
            if gola=='la':
                w=.20+(.34*(1-np.abs(p.v)) if v=='f' else .0);g=(p.u<w)&~(centro(p,v,abre or 3))&TD
                if v=='f': g=((p.u<.2)|((np.abs(p.v)*14<abre+4.5)&(p.u<.62-.02*np.abs(p.v)*14)))&~(centro(p,v,abre))
                if v in'de': g=(p.u<.2)|((p.v>1-(abre+5)/14*.55)&(p.u<.6)&~centro(p,v,abre))
                x.append((g,'tecido2',np.clip(FIOS,-1,1)*.12+.12))
            if gola=='lapela' and v!='c':
                g=(p.u<.5)&(centro(p,v,abre+4.6-p.u*6)&~centro(p,v,abre));x.append((g,ra,.18));x.append((g&(np.abs(p.u-.3)<.02),ra,-.5))
            if gola=='alta': x.append((p.u<.14,ra,.15));x.append((np.abs(p.u-.145)<.013,ra,-.5))
            if gola=='capuz':
                if v=='c': g=np.hypot(p.v*14/11.5,(p.u*Lt-3)/12)<1;x.append((g,ra,.12));x.append((ndi.binary_dilation(g&p.m)&~g,ra,-.6))
                else: g=(p.u<.15);x.append((g,ra,.18));x.append((np.abs(p.u-.155)<.014,ra,-.5))
                if v=='f':
                    for l in(-1,1): x.append(((np.abs(p.v*14-l*3.4)<.7)&(p.u>.15)&(p.u<.42),'tecido2',.3))
            if bot and v=='f': x.append(((np.abs(p.v*14)<.6)&(p.u>.13),ra,-.35));x.append(((np.abs(p.v*14-.1)<1.1)&((p.u*Lt-9)%8<2)&(p.u>.18)&(p.u<.9),'metal',.2))
            if bolso=='canguru' and v=='f':
                g=(np.abs(p.v)*14<8.5-(.86-p.u)*10*(p.u<.72))&(p.u>.58)&(p.u<.86);x.append((ndi.binary_dilation(g)&~g,ra,-.5))
            if bolso=='peito' and v=='f':
                for l in(-1,1):
                    g=(np.abs(p.v*14-l*8)<3)&(p.u>.36)&(p.u<.52);x.append((ndi.binary_dilation(g)&~g&(p.u>.3),ra,-.45))
            if bolso=='baixo' and v=='f':
                for l in(-1,1): x.append(((np.abs(p.v*14-l*(9+(p.u-.66)*12))<.7)&(p.u>.62)&(p.u<.8),ra,-.5))
            if barra: x.append(((p.u>fim-.1)&(p.u<fim),barra,-.05 if barra==ra else 0));x.append((np.abs(p.u-(fim-.105))<.013,ra,-.5))
            if extra: x+=extra(p,v)
            return x
        if p.nome=='braco' and manga:
            m=p.u<manga;x=pano(p,m,ra,est)
            if punho: x.append(((p.u>manga-.17)&m,punho,(np.clip(FIOS,-1,1)*.12+.12) if gola=='la' else .05));x.append((np.abs(p.u-(manga-.175))<.018,ra,-.5))
            return x
    return f
def FS(t=1,b=1,pu=1,**k): return dict(tronco=t,braco=b,pulso=pu,**k)
# ---- parte de baixo ----
def baixo(comp=.93,est=None,ra='tecido',cinto=True,bolso=False,dobra=None,risca=False):
    def f(p,v,k):
        if p.nome=='tronco':
            if k[0]==5 and v in'de': m=p.u>.84
            else: m=p.u>.8
            x=pano(p,m,ra,est)
            if cinto:
                x.append(((p.u>.79)&(p.u<.875),'couro',.05))
                if v=='f': x.append(((np.abs(p.v*14)<2.6)&(p.u>.785)&(p.u<.88),'metal',.15));x.append(((np.abs(p.v*14)<1.1)&(p.u>.81)&(p.u<.855),'couro',-.3))
            return x
        if p.nome=='perna':
            m=p.u<comp;x=pano(p,m,ra,est)
            if dobra: x.append(((p.u>comp-.13)&m,dobra,.14));x.append((np.abs(p.u-(comp-.135))<.014,ra,-.5))
            if bolso:
                s=p.v*(1 if p.lado in'DP' else -1) if v in'fc' else p.v+.1
                g=((s>.25)&(s<.98) if v in'fc' else np.abs(s)<.5)&(p.u>.36)&(p.u<.6)&(p.lado!='T');x.append((g,ra,.1));x.append((ndi.binary_dilation(g)&~g|(g&(np.abs(p.u-.43)<.012)),ra,-.5))
            if risca: x.append(((np.abs(p.v)<.09)&m,ra,.2))
            return x
    return f
def saia(est=None,ra='tecido',prega=False,barra=None,cinto=False):
    def f(p,v,k):
        if p.nome=='saia':
            x=pano(p,TD,ra,est);on=np.sin(p.v*(9 if not prega else 16)+.6);x=[(m,a,d+on*(.10 if not prega else .2)*np.clip(p.u*1.6,0,1)) for m,a,d in x]
            if barra: x.append((p.u>.88,barra,on*.08+.05));x.append((np.abs(p.u-.87)<.02,ra,-.5))
            if cinto: x.append((p.u<.13,'couro',.05))
            return x
        if p.nome=='tronco': return [(p.u>.8,ra,dob)]
    return f
def junta(*fs):
    def f(p,v,k):
        x=[]
        for g in fs: x+=g(p,v,k) or []
        return x
    return f
# ---- calçados ----
def calcado(cano=.0,ra='couro',sola='couro',bico=None,cad=False,tenis=False):
    def f(p,v,k):
        if p.nome=='pe':
            x=[(TD,ra,.02)];x.append((p.v>(.52 if v in'fc' else .42),sola,-.25 if sola=='couro' else .1))
            if bico: x.append((((p.v>.1)&(np.abs(p.u-.5)<.34) if v=='f' else p.u>.74)&(p.v<.5),bico,.12))
            if cad and v=='f': x.append(((np.abs(p.u-.5)<.16)&(p.v<.05)&((p.v*5.5+20)%2.6<1.1),ra if ra=='couro' else 'tecido2',.34 if ra=='couro' else .2))
            if cad and v in'de': x.append(((np.abs(p.u-.62+p.v*.1)<.07)&(p.v<-.1)&((p.v*5.5+20)%2.6<1.2),ra if ra=='couro' else 'tecido2',.34 if ra=='couro' else .2))
            if tenis and v in'de': x.append(((np.abs(p.u-.42+p.v*.18)<.045)&(p.v<.4),'tecido2',.2))
            return x
        if p.nome=='perna' and cano:
            m=p.u>1-cano;x=[(m,ra,.04)]
            if cano>.15: x.append(((p.u>1-cano)&(p.u<1-cano+.07),ra,.25));x.append((np.abs(p.u-(1-cano+.08))<.014,ra,-.5))
            if cad and v=='f': x.append((m&(np.abs(p.v)<.3)&((p.u*Lp)%2.8<1.1)&(p.u>1-cano+.09),ra,.34))
            return x
    return f
CAL=dict(pe=1,canela=1)
j=junta
ROUPA={
# id: (nome, folgas, pintor, lugar)
'camiseta':('Camiseta',FS(.6,1.1),cima(.48),'cima'),
'camiseta_listra':('Camiseta listrada',FS(.6,1.1),cima(.48,est='listra'),'cima'),
'regata':('Regata',FS(.5,0),cima(0,cava=True),'cima'),
'camisa':('Camisa social',FS(.8,1,.7),cima(.97,gola='camisa',bot=True,punho='tecido'),'cima'),
'camisa_xadrez':('Camisa xadrez',FS(.9,1.1,.9),cima(.62,est='xadrez',gola='camisa',bot=True,punho='tecido'),'cima'),
'sueter':('Suéter',FS(1.4,1.5,1.2),cima(.96,gola='alta',punho='tecido',barra='tecido'),'cima'),
'moletom':('Moletom com capuz',FS(1.9,1.9,1.5),cima(.96,gola='capuz',punho='tecido',barra='tecido',bolso='canguru'),'cima'),
'jaqueta_couro':('Jaqueta de couro',FS(1.9,1.7,1.2),cima(.96,gola='lapela',abre=4.2,punho='couro',barra='couro',ra='couro',bolso='baixo'),'cima'),
'jaqueta_aviador':('Jaqueta aviador',FS(2.2,2,1.8),cima(.97,gola='la',abre=3.6,punho='tecido2',barra='couro',ra='couro',dentro='tecido'),'cima'),
'paleto':('Paletó',FS(1.5,1.4,1),cima(.96,gola='lapela',abre=3.2,bolso='baixo'),'cima'),
'colete':('Colete com camisa',FS(1,1.2,.8),None,'cima'),
'calca':('Calça',dict(tronco=.7,perna=.8,canela=.9),baixo(1.01),'baixo'),
'calca_cargo':('Calça cargo',dict(tronco=1,perna=1.5,canela=1.6),baixo(1.01,bolso=True),'baixo'),
'calca_barra':('Calça com barra dobrada',dict(tronco=.7,perna=.9,canela=1.1),baixo(1.01,dobra='tecido'),'baixo'),
'calca_risca':('Calça risca de giz',dict(tronco=.7,perna=.8,canela=.9),baixo(1.01,est='risca'),'baixo'),
'shorts':('Shorts',dict(tronco=.7,perna=1.3),baixo(.5,cinto=False),'baixo'),
'bermuda_xadrez':('Bermuda xadrez',dict(tronco=.7,perna=1.4),baixo(.6,est='xadrez'),'baixo'),
'saia_curta':('Saia',dict(tronco=.8,saia=(24,5,1.5)),saia(cinto=True),'baixo'),
'saia_prega':('Saia de pregas xadrez',dict(tronco=.8,saia=(23,5.5,1.5)),saia(est='xadrez',prega=True),'baixo'),
'vestido':('Vestido liso',FS(.8,1.1,saia=(29,6.5,2)),j(cima(.4),saia(barra='tecido2')),'conjunto'),
'vestido_flor':('Vestido florido',FS(.8,1.1,saia=(29,7,2)),j(cima(.3,est='flor'),saia(est='flor')),'conjunto'),
'vestido_bola':('Vestido de bolinhas',FS(.8,1.1,saia=(27,8,2)),j(cima(.35,est='bolinha'),saia(est='bolinha',cinto=True)),'conjunto'),
'vestido_longo':('Vestido longo',FS(.8,1,.8,saia=(42,8.5,2)),j(cima(.96,punho='tecido2'),saia(barra='tecido2')),'conjunto'),
'macacao':('Macacão com camiseta',dict(tronco=1,braco=1.1,perna=1.2,canela=1.3),None,'conjunto'),
'terno':('Terno completo',FS(1.5,1.4,1,perna=.9,canela=1),j(baixo(1.01,cinto=False),cima(.96,gola='lapela',abre=3.2,bolso='baixo')),'conjunto'),
'pijama':('Pijama listrado',FS(1.3,1.5,1.4,perna=1.5,canela=1.6),j(baixo(1.01,est='risca',cinto=False),cima(.95,est='risca',gola='camisa',bot=True)),'conjunto'),
'tunica':('Túnica com cinto',FS(1.6,1.9,2.2,saia=(38,6,2)),None,'conjunto'),
'botas':('Botas',CAL,calcado(.3,cad=True),'pes'),
'botas_altas':('Botas de cano alto',CAL,calcado(.46),'pes'),
'tenis':('Tênis',CAL,calcado(.08,ra='tecido',sola='tecido2',bico='tecido2',cad=True,tenis=True),'pes'),
'sapato':('Sapato social',dict(pe=.6,canela=.6),calcado(.06),'pes'),
}
def colete(p,v,k):
    x=cima(.97,gola='camisa',ra='tecido2',punho='tecido2')(p,v,k)
    if p.nome=='tronco':
        g=TD&~((p.u<.42)&(np.abs(p.v)*14<7*(1-p.u/.42)+.5)) if v=='f' else (p.u>.05)&((p.v<.72)|(p.u>.35) if v in'de' else TD)
        x.append((g,'tecido',dob))
        if v=='f': x.append(((np.abs(p.v*14)<.6)&(p.u>.42),'tecido',-.45));x.append(((np.abs(p.v*14-2)<1.1)&((p.u*Lt-18.5)%7<2)&(p.u>.44)&(p.u<.95),'metal',.2))
        if v=='c': x.append(((p.u>.7)&(p.u<.76),'tecido',-.3))
    return x
ROUPA['colete']=ROUPA['colete'][:2]+(colete,'cima')
def macacao(p,v,k):
    if p.nome in('braco',): return pano(p,p.u<.48,'tecido2')
    if p.nome=='perna': return baixo(1.01,cinto=False,dobra='tecido',bolso=False)(p,v,k)
    if p.nome=='tronco':
        x=pano(p,~decote(p,v),'tecido2');bd=np.abs(p.v)*14
        g=(p.u>.62)|((bd<8.5)&(p.u>.34) if v=='f' else (p.v>.45)&(p.u>.36) if v in'de' else (bd<7)&(p.u>.5))
        al=((np.abs(bd-7)<1.5)&(p.u<.4) if v=='f' else (np.abs(bd-(2+p.u*10))<1.5)&(p.u<.55) if v=='c' else (np.abs(p.v-.25)<.16)&(p.u<.63))
        x+=[(g,'tecido',dob),(ndi.binary_dilation(g&p.m)&~g,'tecido',-.6),(al,'tecido',.12)]
        if v=='f':
            x.append(((np.hypot(bd-7,(p.u-.37)*Lt)<1.5),'metal',.3));b=(bd<4.5)&(p.u>.45)&(p.u<.6);x.append((ndi.binary_dilation(b)&~b,'tecido',-.45))
        return x
ROUPA['macacao']=ROUPA['macacao'][:2]+(macacao,'conjunto')
def tunica(p,v,k):
    x=(cima(.94,punho='tecido2')(p,v,k) or [])+(saia(barra='tecido2')(p,v,k) or [])
    if p.nome=='tronco': x.append(((p.u>.76)&(p.u<.9),'couro',.05))
    if p.nome=='saia': x.append((p.u<.06,'couro',0))
    if p.nome=='saia' and v=='f': x.append(((np.abs(p.v*16-3)<1.2)&(p.u<.42),'couro',.1))
    if p.nome=='tronco' and v=='f': x.append(((np.abs(p.v*14)<1.5)&(p.u<.76)&(p.u>.1),'tecido2',0))
    return x
ROUPA['tunica']=ROUPA['tunica'][:2]+(tunica,'conjunto')
