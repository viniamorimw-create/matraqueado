"""Transforma as folhas de arte (arte_origem/) em peças do Criador. Depois rode gera.py para refazer o catálogo."""
from chapeus import *
from base import B2
import json,os,re,unicodedata
CHAVES={t for l in R.values() for t in l}|set(X_PELO)|set(X_CLARO)
TOTAL=40;REG=json.load(open(B2+'arte.json')) if os.path.exists(B2+'arte.json') else {}
def sid(t): return re.sub('[^a-z0-9]+','_',unicodedata.normalize('NFD',t).encode('ascii','ignore').decode().lower()).strip('_')
def salva(pid,slot,nome,f,cores=40,**k):
    s=np.zeros((H*6,W*8,4),np.uint8)
    for r,c in CELS: s[r*H:r*H+H,c*W:c*W+W]=f(r,c)
    m=s[...,3]>0
    if cores:
        px=Image.fromarray(s[m][:,:3][None]);q=px.quantize(cores,method=Image.Quantize.MAXCOVERAGE,dither=Image.Dither.NONE,kmeans=3).convert('RGB');s[m,:3]=np.array(q)[0]
        for t in np.unique(s[m][:,:3],axis=0):
            if tuple(int(z) for z in t) in CHAVES: s[(s[...,:3]==t).all(-1)&m,2]=min(255,int(t[2])+1) if tuple(t[:2])+(t[2]+1,) not in CHAVES else max(0,int(t[2])-1)
    u=np.unique(s[m][:,:3],axis=0);ix=np.zeros(m.shape,np.uint8)
    for i,t in enumerate(u): ix[(s[...,:3]==t).all(-1)&m]=i+1
    assert len(u)<255;im=Image.fromarray(ix,'P');im.putpalette([0,0,0]+[int(z) for t in u for z in t]);im.save(f'{B2}pecas/{pid}.png',transparency=0,optimize=True)
    REG[pid]=dict(slot=slot,nome=nome,arte=dict(meus=TOTAL,total=TOTAL),cor=None,rampas=[],**k);print(pid,len(u),flush=True)
if __name__=='__main__':
    for t,i,n in(('atletico','cor_claro','Atlético'),('esguio','cor_esguio','Esguio'),('cheinho','cor_cheinho','Cheinho')): salva(i,'corpo',n,lambda r,c:quadro_corpo(t,r,c),0)
    salva('cau_felpuda','cauda','Cauda felpuda',cauda_arte,0)
    TR={0:'rou_jaqueta_aviador',2:'rou_jaqueta_couro',6:'rou_moletom',11:'rou_camisa_xadrez',9:'rou_sueter'}
    for k,n in enumerate(NOMES): salva(TR.get(k,'rou_'+sid(n)),'cima',n,lambda r,c:quadro(roupa(k),'cima',r,c))
    for k,i,n in((14,'rou_calca','Calça social marrom'),(1,'rou_calca_barra','Calça jeans'),(7,'rou_calca_cargo','Calça cargo preta'),(0,'rou_calca_cargo_marrom','Calça cargo marrom'),(13,'rou_calca_caqui','Calça cáqui'),(5,'rou_calca_jogger','Calça jogger')): salva(i,'baixo',n,lambda r,c:quadro(roupa(k),'baixo',r,c))
    for k,i,n in((0,'rou_botas','Botas marrons'),(3,'rou_tenis','Tênis vermelho'),(2,'rou_botas_pretas','Botas pretas'),(1,'rou_tenis_branco','Tênis branco'),(4,'rou_tenis_preto','Tênis preto')): salva(i,'pes',n,lambda r,c:quadro(roupa(k),'pes',r,c))
    for k,n in zip(range(15,20),LONGOS): salva('rou_'+sid(n),'conjunto',n,lambda r,c:quadro(casaco(k),'conjunto',r,c),ocupa=['cima','baixo'])
    for i,h in enumerate(HT):
        d=chapeu(i);salva('ace_'+(h[1] or sid(h[0])),'chapeu',h[0],lambda r,c:posta_(d,r,c),32)
    json.dump(REG,open(B2+'arte.json','w'),ensure_ascii=False,indent=1)
    hx2=lambda l:['#%02x%02x%02x'%t for t in l];json.dump(dict(pelo=hx2(X_PELO),claro=hx2(X_CLARO)),open(B2+'extras.json','w'))
    print(len(REG),'peças de arte')
