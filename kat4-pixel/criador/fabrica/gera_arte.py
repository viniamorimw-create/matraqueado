"""Transforma as folhas de arte (arte_origem/) em peças do Criador. Depois rode gera.py para refazer o catálogo."""
from chapeus import *
from pincel import RR,pinta
from cabecas6 import cabeca6,ESP6,amostra,fundo as fundo_,K as K_,XF,YF,lum
from acess import posta
from base import B2
import json,os,re,unicodedata
CHAVES={t for l in [*R.values(),*RR.values()] for t in l}|set(X_PELO)|set(X_CLARO)
TOTAL=len(CELS);REG=json.load(open(B2+'arte.json')) if os.path.exists(B2+'arte.json') else {}
def sid(t): return re.sub('[^a-z0-9]+','_',unicodedata.normalize('NFD',t).encode('ascii','ignore').decode().lower()).strip('_')
from fantoche import arremate
from pincel import junta
from acabamento import acaba,grupos,iguala
def acab(q,slot,r,c): return acaba(arremate(q,slot in('corpo','cima','baixo','conjunto','pes')) if slot not in('cabeca','pescoco','olhos') else q,r,c,slot)
def salva(pid,slot,nome,f,cores=22,**k):
    if os.environ.get('SO') and pid not in os.environ['SO'].split(','): return
    s=np.zeros((H*LIN,W*8,4),np.uint8);tem=slot in('cima','baixo','conjunto','pes');eq={v:iguala(f(4,0),f(4,2 if v!='c' else 1)) if tem and v!='f' else (lambda q:q) for v in 'fcde'}
    for r,c in CELS: s[r*H:r*H+H,c*W:c*W+W]=acab(eq[viste(r,c)](f(r,c)),slot,r,c)
    m=s[...,3]>0
    if cores:
        s[m&(lum(s[...,:3].astype(float))<24),:3]=OUT   # traço todo na mesma cor
        px=Image.fromarray(s[m][:,:3][None]);q=px.quantize(cores,method=Image.Quantize.MAXCOVERAGE,dither=Image.Dither.NONE,kmeans=3).convert('RGB');s[m,:3]=np.array(q)[0]
        for r,c in CELS: s[r*H:r*H+H,c*W:c*W+W]=grupos(s[r*H:r*H+H,c*W:c*W+W])
        for t in np.unique(s[m][:,:3],axis=0):
            if tuple(int(z) for z in t) in CHAVES: s[(s[...,:3]==t).all(-1)&m,2]=min(255,int(t[2])+1) if tuple(t[:2])+(t[2]+1,) not in CHAVES else max(0,int(t[2])-1)
    u=np.unique(s[m][:,:3],axis=0);ix=np.zeros(m.shape,np.uint8)
    for i,t in enumerate(u): ix[(s[...,:3]==t).all(-1)&m]=i+1
    assert len(u)<255;im=Image.fromarray(ix,'P');im.putpalette([0,0,0]+[int(z) for t in u for z in t]);im.save(f'{B2}pecas/{pid}.png',transparency=0,optimize=True)
    REG[pid]=dict(slot=slot,nome=nome,arte=dict(meus=TOTAL,total=TOTAL),cor=None,rampas=[],**k);print(pid,len(u),flush=True)
def lenco(v):
    "o lenço da folha de modelo, nas cores-chave do tecido; de costas é o nó"
    import acess
    if v=='c': return acess.lenco('c')
    if v=='d':   # de lado: faixa no pescoço e o triângulo caindo sobre o peito, com duas dobras
        from acess import nova,poe,poli,X0,Y0,xx,yy
        g=nova();m=poli([(X0-10,Y0-3),(X0+9,Y0-4),(X0+13,Y0+2),(X0+16.5,Y0+9),(X0+16,Y0+17),(X0+10,Y0+10),(X0+3,Y0+4.5),(X0-10,Y0+2)]);d=(xx-X0)*.55+(yy-Y0);poe(g,m,'tecido',.60+(xx-X0)*.014-(yy-Y0)*.008-((d>4)&(d<5.4))*.22-((d>11.5)&(d<12.9))*.2);return g
    a=amostra(v);R_,G,B=a[...,0],a[...,1],a[...,2];m=(R_>95)&(G<82)&(B<84)&(R_>G*1.9)&(YF>-4)&(YF<18)&((np.abs(XF)<13) if v=='f' else (XF>0)&(XF<22));m=ndi.binary_closing(m,np.ones((9,9)));m=ndi.binary_opening(m,np.ones((5,5)))
    fx=(YF>-3.2)&(YF<1.6-np.abs(XF)*.10)&(np.abs(XF)<11.4) if v=='f' else (YF>-3.5-(XF+9)*.0)&(YF<-.9+np.clip(XF+9,0,20)*.17)&(XF>-9.5)&(XF<9.5)
    m|=fx
    Lz=ndi.gaussian_filter(R_*.5+G*.5,1.5);bom=(R_>95)&(G<82)&~(fx&(YF<-1));t=np.where(bom,(Lz-62)/78,.36+.16*((XF*.22+YF)>-1.3));bl=lambda z:z.reshape(H,K_,W,K_).mean((1,3));mm=bl(m.astype(float))>.5;tt=bl(t*m)/np.maximum(bl(m.astype(float)),.01)
    g=np.zeros((H,W,4),np.uint8);e=ndi.binary_dilation(mm)&~mm;g[e]=OUT+(255,);pinta(g,mm,'tecido',np.clip(tt,.12,.95));return g
if __name__=='__main__':
    for t,i,n in(('atletico','cor_claro','Atlético'),('esguio','cor_esguio','Esguio'),('cheinho','cor_cheinho','Cheinho')): salva(i,'corpo',n,lambda r,c:quadro_corpo(t,r,c),0)
    salva('cau_felpuda','cauda','Cauda felpuda',cauda_arte,0)
    TR={0:'rou_jaqueta_aviador',2:'rou_jaqueta_couro',6:'rou_moletom',11:'rou_camisa_xadrez',9:'rou_sueter'}
    for k,n in enumerate(NOMES): salva(TR.get(k,'rou_'+sid(n)),'cima',n,lambda r,c:quadro(roupa(k),'cima',r,c))
    for k,i,n in((14,'rou_calca','Calça social marrom'),(1,'rou_calca_barra','Calça jeans'),(7,'rou_calca_cargo','Calça cargo preta'),(0,'rou_calca_cargo_marrom','Calça cargo marrom'),(13,'rou_calca_caqui','Calça cáqui'),(5,'rou_calca_jogger','Calça jogger')): salva(i,'baixo',n,lambda r,c:quadro(roupa(k),'baixo',r,c))
    for k,i,n in((0,'rou_botas','Botas marrons'),(3,'rou_tenis','Tênis vermelho'),(2,'rou_botas_pretas','Botas pretas'),(1,'rou_tenis_branco','Tênis branco'),(4,'rou_tenis_preto','Tênis preto')): salva(i,'pes',n,lambda r,c:quadro(roupa(k),'pes',r,c))
    for k,n in zip(range(15,20),LONGOS): salva('rou_'+sid(n),'conjunto',n,lambda r,c:quadro(casaco(k),'conjunto',r,c),ocupa=['cima','baixo'])
    for i,h in enumerate(HT):
        d=chapeu(i);salva('ace_'+(h[1] or sid(h[0])),'chapeu',h[0],lambda r,c:posta_(d,r,c),22)
    import modelo_roupa as MR
    for i,n,sl,co in(('rou_jaqueta_purim','Jaqueta do Purim','cima',30),('rou_calca_purim','Calça de barra dobrada','baixo',18),('rou_botas_cadarco','Botas de cadarço','pes',22)): salva(i,sl,n,lambda r,c:quadro(MR.purim(),sl,r,c),co)
    # folha de modelo: cabeça do gato bicolor e lenço
    m={v:cabeca6(v,**ESP6['gato_bicolor'][1]) for v in 'fcd'};salva('cab_gato_bicolor','cabeca','Gato bicolor',lambda r,c:posta(m['d' if viste(r,c)=='e' else viste(r,c)],r,c),0)
    l={v:lenco(v) for v in 'fcd'};salva('ace_lenco','pescoco','Lenço vermelho',lambda r,c:posta(l['d' if viste(r,c)=='e' else viste(r,c)],r,c),0)
    json.dump(REG,open(B2+'arte.json','w'),ensure_ascii=False,indent=1)
    print(len(REG),'peças de arte')
