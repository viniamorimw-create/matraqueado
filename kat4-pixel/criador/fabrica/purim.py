"""Bancada do Purim: as aulas de pixel art são aplicadas primeiro só nele. Gera e registra apenas as peças do Purim,
sem refazer o acervo. Quando o aprendizado fechar, o que deu certo passa pro rig/acabamento e vale pra todo o elenco.
Rode depois de gera_arte.py/gera.py (se eles rodarem), porque este aqui dá a palavra final nas peças dele."""
from gera_arte import *
import gera_arte as GA,modelo_roupa as MR,acabamento as AC
from acabamento import clareia,rampa_de,LU,escuro
from caudas6 import cauda6
from rig import viste,bal,ancora,xx,yy
def borda_luz(q,a):
    "perfil esquerdo: o arco claro da nuca é do desenho espelhado. apaga na nuca (direita) e acende no alto da testa (esquerda)"
    q=q.copy();m=q[...,3]>0;d=ndi.distance_transform_edt(m);L=LU(q[...,:3]);rd=rampa_de(q);ok=m&~escuro(q)&(yy<a[1]-9);x=xx-a[0]
    for i in np.unique(rd[ok]):
        k=ok&(rd==i)
        if k.sum()<60 or np.median(L[k])>150: continue
        md=np.median(L[k]);z=k&(x>3)&(d<9)&(L>md);clareia(q,z,L*0+md-4*(d<4));clareia(q,k&(x<-2)&(x>-16)&(d>1.2)&(d<3.6)&(yy<a[1]-22),L+20)
    return q
def cauda(r,c):
    "nasce na pelve (3 px mais baixo), com a raiz na sombra"
    v=viste(r,c);q=cauda6('mechas',r,c);s=r==5
    if not s: q=np.vstack([np.zeros((3,W,4),np.uint8),q[:-3]])
    x0=dict(f=55,c=55,d=54,e=114-54)[v] if not s else dict(f=55,c=55,d=49,e=65)[v];y0=(104 if not s else 99)+bal(r,c);d=np.hypot(xx-x0,(yy-y0)*.8);q=q.copy()
    m=(q[...,3]>0)&~escuro(q)&(d<15);clareia(q,m,LU(q[...,:3])*np.where(d<9,.58,.78));return q
def lenco_(v):
    if v!='d': return GA.lenco(v)
    from acess import nova,poe,poli,X0,Y0
    g=nova();m=poli([(X0-10,Y0-3),(X0+8,Y0-4),(X0+11,Y0+1),(X0+14,Y0+8),(X0+13,Y0+16),(X0+8,Y0+11),(X0+2,Y0+5),(X0-10,Y0+2)]);d=(xx-X0)*.55+(yy-Y0);poe(g,m,'tecido',.60+(xx-X0)*.014-(yy-Y0)*.008-((d>4)&(d<5.4))*.22-((d>11.5)&(d<12.9))*.2);return g
def contorno(q):
    "traço fechado em toda a borda da roupa, mesmo onde o tecido já é escuro"
    m=q[...,3]>0;b=m&~ndi.binary_erosion(m,border_value=1);q=q.copy();q[b,:3]=OUT;return q
if __name__=='__main__':
    cab={v:cabeca6(v,**ESP6['gato_bicolor'][1]) for v in 'fcd'};U=lambda r,c:'d' if viste(r,c)=='e' else viste(r,c)
    ac=GA.acab;GA.acab=lambda q,s,r,c:borda_luz(ac(q,s,r,c),ancora(r,c)) if viste(r,c)=='e' else ac(q,s,r,c)
    salva('cab_gato_bicolor','cabeca','Gato bicolor',lambda r,c:posta(cab[U(r,c)],r,c),0);GA.acab=ac
    salva('cau_purim','cauda','Cauda do Purim',cauda,0)
    le={v:lenco_(v) for v in 'fcd'};salva('ace_lenco_purim','pescoco','Lenço do Purim',lambda r,c:posta(le[U(r,c)],r,c),0)
    for i,n,sl,co in(('rou_jaqueta_purim','Jaqueta do Purim','cima',30),('rou_calca_purim','Calça do Purim','baixo',20),('rou_botas_cadarco','Botas do Purim','pes',26)): salva(i,sl,n,lambda r,c:contorno(quadro(MR.purim(),sl,r,c)),co)
    json.dump(REG,open(B2+'arte.json','w'),ensure_ascii=False,indent=1)
    C=json.load(open(B2+'catalogo.json'));P={p['id']:p for p in C['pecas']}
    for i in('cab_gato_bicolor','cau_purim','ace_lenco_purim','rou_jaqueta_purim','rou_calca_purim','rou_botas_cadarco'):
        if i in P: P[i].update(REG[i])
        else: C['pecas'].append(dict(id=i,**REG[i]))
    P={p['id']:p for p in C['pecas']};P['cau_purim']['rampas']=['pelo'];P['cab_gato_bicolor']['cauda']='cau_purim';json.dump(C,open(B2+'catalogo.json','w'),ensure_ascii=False,separators=(',',':'));print(len(C['pecas']),'peças')
