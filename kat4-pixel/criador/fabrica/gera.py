"""Gera o banco de peças genéricas (pecas/*.png + catalogo.json)."""
from acess import *
from olhos6 import *
from caudas6 import *
from corpos6 import *
from roupas6 import V6
from gera_arte import acab
from pincel import junta
from acess import poli,el
import os,shutil,sys
DST=sys.argv[1] if len(sys.argv)>1 else B2
os.makedirs(DST+'pecas',exist_ok=True)
U=lambda v:'d' if v=='e' else v
NAT={ # pelagem natural: pelo, claro, mancha, rosa, olho
'gato':'#8a6a4e #efe2cc #4a382c #cf8a84 #5f9a4a','gato_bicolor':'#6b3a29 #f2e3c9 #33211d #cf8a84 #3f7fb1','gato_tricolor':'#c9732f #f4ead8 #3a2a26 #d98c84 #c98f2c','gato_tigrado':'#c47a34 #f3dcb4 #7a3d18 #d08478 #6fa04a','gato_siames':'#d9c3a0 #efe2cc #3b2a26 #a87a74 #4f9fd6','gato_liso':'#3a3640 #6a6472 #1d1a22 #8a5f68 #d6a92e',
'cachorro':'#b98a55 #f0dfc0 #5c3a24 #b96c66 #5a3a22','salsicha':'#6b3a24 #c98a4e #2a1915 #b96c66 #5a3a22','viralata':'#c98a48 #f0d6a8 #3a2620 #b96c66 #6a4422','lobo':'#6c717c #dcdde0 #24262c #a87a78 #d6a92e','guara':'#b8582a #efdcc0 #241a1a #b98a80 #b5791f','raposa':'#cf6a28 #f5ead8 #33211d #b98a80 #5f8a3a','guaxinim':'#8c7a6c #e6dccb #2a2528 #a8807a #8a6a30',
'onca':'#d79a3e #f3e0b8 #3a2418 #cf8a84 #7f9a3a','leao':'#cf9a4a #f0dcb0 #7a3f1c #c98078 #a8701f','urso':'#7a4a2c #c9a074 #2e1e18 #b07a70 #4a2e1c','panda':'#ece8e0 #f7f3ec #25222a #c98a88 #4a3426','coelho':'#b8aa9c #f2ece2 #5a4c44 #dc9a98 #8a4a4a','rato':'#85808a #d8d2d2 #37333c #e0a0a0 #4a3030','capivara':'#946238 #c79a66 #5a3a24 #8a5a48 #3a2418','coruja':'#86603e #ecd9b6 #4a3224 #b98a60 #d99a22'}
CAUDA={'gato':'media','gato_bicolor':'felpuda','gato_tricolor':'media','gato_tigrado':'tigrada','gato_siames':'siames','gato_liso':'fina','cachorro':'media','salsicha':'salsicha','viralata':'media','lobo':'lobo','guara':'raposa','raposa':'raposa','guaxinim':'anelada','onca':'pinta','leao':'leao','urso':'curta','panda':'curta','coelho':'pompom','rato':'fina','capivara':'toco','coruja':'pena'}
CORPO_N={'gato_tigrado':'tigre','gato_siames':'luvas','gato_liso':'liso','onca':'pinta','panda':'panda','guara':'luvas','raposa':'luvas','leao':'liso','rato':'claro'}
COR={ # cor de fábrica: tecido, tecido2, couro
'camiseta':'#d8d2c4','camiseta_listra':'#2f4a7a #ece4d2','regata':'#e4ddd0','camisa':'#e6e0d2','camisa_xadrez':'#a83a30 #2b2430','sueter':'#3f6b52','moletom':'#4a5a86 #e0dace','jaqueta_couro':'#9a3a34 #2a2730 #3a2a28','jaqueta_aviador':'#c9bda4 #e8d6b4 #7a4a30','paleto':'#3a3f52 #e8e2d4','colete':'#7b2530 #ece2cc',
'calca':'#4a5568','calca_cargo':'#6a6b42','calca_barra':'#35507a','calca_risca':'#3a3640 #8a8694','shorts':'#b08a4a','bermuda_xadrez':'#4a7a6a #e8dfc8','saia_curta':'#3a3248','saia_prega':'#7b2530 #d8c49a',
'vestido':'#4f7fa8 #f0e8d8','vestido_flor':'#c0303a #f0b04a','vestido_bola':'#2f5a4a #f0e8d8','vestido_longo':'#6a3a78 #e0c070','macacao':'#3f5f8f #e8dcc4','terno':'#2e3344 #ece6d8','pijama':'#7a9ac0 #eef0f0','tunica':'#4a6a42 #d8b860',
'botas':'#7a4a30','botas_altas':'#553a30','tenis':'#c0453a #efe8dc','sapato':'#43302f'}
AC={'palha':'#a8323a #e6c070','cartola':'#2c2a34 #a8323a','boina':'#6a5a4a','bone':'#3a5f9a #e8e0d0','gorro':'#b04a30 #ece2d0','coroa':'#b8283a','laco':'#d8567a','flor':'#e8708a','chifres':'#a82a2a','oculos':'','escuros':'','tapa':'','lenco':'#c42a2e','cachecol':'#3f6b52 #e8dcc0','borboleta':'#a8202c','gravata':'#2f4a7a','colar':'','coleira':'#c42a2e','capa':'#7b2530'}
CHV={t:(n,i) for n,l in RR.items() for i,t in enumerate(l)};CHV.update({t:(n,i) for n,l in R.items() for i,t in enumerate(l)});CHV.update({t:('pelo',0) for t in X_PELO});CHV.update({t:('claro',0) for t in X_CLARO})
cat=[]
ARTE=json.load(open(DST+'arte.json')) if os.path.exists(DST+'arte.json') else {}   # peças que já têm arte final
def salva(pid,slot,nome,f,cor=None,**k):
    s=np.zeros((H*LIN,W*8,4),np.uint8)
    for r,c in CELS: s[r*H:r*H+H,c*W:c*W+W]=junta(acab(f(r,c),slot),1,120) if slot in('corpo','cima','baixo','conjunto','pes') else f(r,c)
    u=np.unique(s[s[...,3]>0][:,:3],axis=0);ra=[]
    for t in u:
        n=CHV.get(tuple(int(z) for z in t))
        if n and n[0] not in ra: ra.append(n[0])
    im=Image.fromarray(s);P_=[tuple(int(z) for z in t) for t in u];assert len(P_)<255,(pid,len(P_))
    ix=np.zeros(s.shape[:2],np.uint8)
    for i,t in enumerate(P_): ix[(s[...,:3]==t).all(-1)&(s[...,3]>0)]=i+1
    q=Image.fromarray(ix,'P');q.putpalette([0,0,0]+[z for t in P_ for z in t]);
    if pid not in ARTE: q.save(f'{DST}pecas/{pid}.png',transparency=0,optimize=True)
    d=dict(id=pid,slot=slot,nome=nome,rampas=[n for n in R if n in ra and n!='mancha_']);
    if cor:
        ks=['tecido','tecido2','couro'] if ('tecido' in ra or 'tecido2' in ra) else ['couro'];d['cor']=dict(zip(ks,cor.split()))
    d.update(k);d.update(ARTE.get(pid,{}));cat.append(d)
def fixo(fn):
    m={v:fn(v) for v in 'fcd'};a=ASSIM.get(fn.__name__ if fn.__name__!='<lambda>' else None)
    if a: m['e']=a()
    return lambda r,c:posta(m[viste(r,c) if viste(r,c) in m else 'd'],r,c)
# peça com um lado diferente do outro: o que aparece virado pra esquerda é o OUTRO lado do corpo, não o espelho
ASSIM={'tricolor':lambda:cabeca6('d',bruto=True,mk='nada'),'tapa':lambda:tapa('e')}
def tricolor(v): return cabeca6(v,**ESP6['gato_tricolor'][1])
if __name__=='__main__':
    for k,(n,d) in ESP6.items():
        pl=dict(zip(['pelo','claro','mancha','rosa','olho'],NAT[k].split()));salva('cab_'+k,'cabeca',n,fixo(tricolor if k=='gato_tricolor' else lambda v:cabeca6(v,**d)),pelagem=pl,cauda='cau_'+CAUDA[k],corpo='cor_'+CORPO_N.get(k,'claro'))
    for k,n in NO6.items(): salva('olh_'+k,'olhos',n,fixo(lambda v:olhos6(k,v)))
    salva('cor_claro','corpo','Peito claro',lambda r,c:np.zeros((H,W,4),np.uint8))
    for k,n in CORPO6.items(): salva('cor_'+k,'corpo',n,lambda r,c:corpo6(k,r,c))
    salva('cau_felpuda','cauda','Cauda felpuda',lambda r,c:np.zeros((H,W,4),np.uint8))
    for k,(n,*_) in CAU6.items(): salva('cau_'+k,'cauda',n,lambda r,c:cauda6(k,r,c))
    NV=V6()
    for k,(n,fs,f,sl) in ROUPA.items():
        ex={}
        if sl=='conjunto': ex['ocupa']=['cima','baixo']
        if k=='botas_altas': ex['sobre']=True
        salva('rou_'+k,sl,n,NV.get(k) or (lambda r,c:cena(r,c,fs,f)),COR[k],**ex)
    for sl,T in (('chapeu',CAB),('rosto',ROS),('pescoco',PES)):
        for k,(n,f) in T.items(): salva('ace_'+k,sl,n,fixo(f),AC[k])
    salva('ace_capa','costas','Capa',capa,AC['capa'])
    ids={p['id'] for p in cat};cat+=[dict(id=k,**v) for k,v in ARTE.items() if k not in ids]   # peças novas, que só existem como arte
    hexa=lambda t:'#%02x%02x%02x'%t
    json.dump(dict(rampas={n:[hexa(t) for t in l] for n,l in R.items() if n!='mancha_'},extras={n:[hexa(t) for t in dict.fromkeys([*RR[n],*(X_PELO if n=='pelo' else X_CLARO if n=='claro' else [])]) if t not in R[n]] for n in R if n!='mancha_'},linhas=LIN,ancoras={f'{r},{c}':ancora(r,c) for r,c in CELS},pecas=cat),open(DST+'catalogo.json','w'),ensure_ascii=False,separators=(',',':'))
    print(len(cat),sum(os.path.getsize(f'{DST}pecas/{p["id"]}.png') for p in cat)//1024,'KB')
