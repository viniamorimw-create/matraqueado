"""Corpos v6: o corpo atlético do Vinicius, com a pelagem trocada (listra, rosetas, patas escuras) presa em cada membro."""
from arte import *
BASE=[*X_PELO];EH_P={t for t in X_PELO}|set(R['pelo'])|set(RR['pelo']);EH_C={t for t in X_CLARO}|set(R['claro'])|set(RR['claro'])
def _m(q,S): a=q[...,:3].astype(int);k=(a[...,0]<<16)|(a[...,1]<<8)|a[...,2];return np.isin(k,[(r<<16)|(g<<8)|b for r,g,b in S])&(q[...,3]>0)
@lru_cache(None)
def _q(r,c): return quadro_corpo('atletico',r,c)
RUI=ndi.gaussian_filter(np.random.RandomState(7).rand(90,60),(2.2,.8),mode='wrap');RUI=(RUI-RUI.mean())/RUI.std()
def padrao(tipo,p,v):
    y,x=xy(p);n=RUI[(y+20).astype(int)%90,(x+30+12*(p.lado in'DP')).astype(int)%60];ax=np.abs(x);o=np.zeros((H,W),bool);N=p.nome
    if tipo=='tigre':
        if N=='tronco': return (((y+ax*.55+n*.5)%6.6)<2.2)&((ax>5.5+n) if v=='f' else (ax>1.5) if v=='c' else (x<5))
        if N in('braco','perna'): return (((y-ax*.25+n*.5)%6.4)<2.1)&(p.u>.12)
    if tipo=='pinta' and N in('tronco','braco','perna'):
        l=np.floor(y/6);a=(x+40+(l%2)*3.6)%7.2-3.6;b=y%6-3;d=np.hypot(a/1.05,b);return (d<2.7)&(d>1.15)&~((a>.6)&(np.abs(b)<1))&~((np.abs(p.v)<.42)&(N=='tronco')&(v=='f'))
    if tipo=='luvas' and N in('braco','perna','mao','pe'): return o|True if N in('mao','pe') else p.u>.52+n*.035
    if tipo=='panda': return o|True if N!='tronco' else p.u<.27+n*.02
    return o
def corpo6(tipo,r,c):
    v=viste(r,c)
    if v=='e': return corpo6(tipo,*par(r,c))[:,::-1]
    q=_q(r,c).copy();cl=_m(q,EH_C);pe=_m(q,EH_P);op=q[...,3]>0;L=lum(q[...,:3].astype(float));man=np.zeros((H,W),bool);dono=np.full((H,W),99.);tom_=np.zeros((H,W));nm=np.full((H,W),-1)
    sk=esqueleto(r,c)
    for i,p in enumerate(sk):
        d=np.maximum(p.d,0);m=(d<2.6)&(d<=dono+.01);m|=p.d<=0;dono[m]=d[m];nm[m]=i
    for i,p in enumerate(sk):
        if p.nome=='mao' and p.lado!='T': m=(p.d<4)&~np.logical_or.reduce([z.d<0 for z in sk if z.nome=='braco' and z.lado==p.lado]);nm[m]=i
    for i,p in enumerate(sk):
        m=nm==i;man[m]=padrao(tipo,p,v)[m]
    tp=np.clip((L-34)/112,0,.99);tc=np.clip((L-80)/118,0,.99);t=np.where(cl,tc,tp)
    if tipo in('liso','luvas'): pinta(q,cl,'pelo',np.clip(tc*.34+.42,0,.95),.0)
    man&=(pe|cl)
    if tipo in('tigre','pinta'): man&=pe
    pinta(q,man,'mancha',np.clip(np.where(cl,tc*.5+.12,t*.95),0,.95),.0);return q
CORPO6={'liso':'Liso','tigre':'Tigrado','pinta':'Pintado','luvas':'Patas escuras','panda':'Panda'}
