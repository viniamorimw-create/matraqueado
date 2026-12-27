# folhas extras: corrida, começar/parar, parado de frente animado, pose diagonal de costas, corpo sem cauda + caudas soltas
import runpy, sys, json, numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.argv=['converter','mestre']; G=runpy.run_path('/home/claude/kat4px_src/andar2/converter.py', run_name='lib')
eh_fundo, quant, limpa, contorno, piscar, hx, RAMPAS = G['eh_fundo'], G['quant'], G['limpa'], G['contorno'], G['piscar'], G['hx'], G['RAMPAS']
ALT, E = G['ALT'], G['E']
U='/mnt/user-data/uploads/'
def pecas(path, n, ordem='x'):
    im=np.array(Image.open(path).convert('RGB')); m=~eh_fundo(im); m=nd.binary_opening(m,iterations=1); m=nd.binary_erosion(m,iterations=2)
    lab,k=nd.label(nd.binary_dilation(m,iterations=5)); tam=nd.sum(m,lab,range(1,k+1)); ids=np.argsort(tam)[::-1][:n]+1; sl=nd.find_objects(lab); out=[]
    for i in ids:
        s=sl[i-1]; mm=(lab[s]==i)&m[s]; cheio=nd.binary_fill_holes(mm); bur=cheio&~mm; lb,nb=nd.label(bur)
        for j in range(1,nb+1):
            if (lb==j).sum()<1500: mm|=(lb==j)
        idx=nd.distance_transform_edt(~((lab[s]==i)&m[s]),return_distances=False,return_indices=True); sub=im[s][idx[0],idx[1]]
        out.append(((s[0].start,s[1].start),np.dstack([sub,(mm*255).astype(np.uint8)])))
    if ordem=='x': out.sort(key=lambda t:t[0][1])
    else: out.sort(key=lambda t:(t[0][0]//150,t[0][1]))  # grade: linha e depois coluna
    return [r for _,r in out]
def reduz(qs, k):
    return [np.array(Image.fromarray(q,'RGBA').resize((max(1,round(q.shape[1]*k)),max(1,round(q.shape[0]*k))),Image.BOX)) for q in qs]
def px(qs): return [contorno(limpa(quant(q))) for q in qs]
esp=lambda l:[np.ascontiguousarray(q[:,::-1]) for q in l]
def cabeca(qs):  # largura mediana da cabeça (40 a 90 px abaixo do topo, na fonte)
    w=[]
    for x in qs:
        a=x[...,3]>0; top=np.where(a.any(1))[0].min()
        w+= [np.ptp(np.where(a[top+y])[0]) for y in range(40,90) if a[top+y].any()]
    return float(np.median(w))
# referência de tamanho: a caminhada lateral (a corrida e o começar/parar se ajustam pela cabeça, não pela altura — correndo ele fica mais baixo e não pode crescer)
ref=pecas(U+'3384d7d6-image.png',8); K_REF=ALT/max(q.shape[0] for q in ref); CAB_REF=cabeca(ref)
def k_cabeca(qs): return K_REF*CAB_REF/cabeca(qs)
def encolher_cabeca(q, f=0.88, corte=0.40):
    # a folha de corrida veio mais "chibi" (cabeça grande pro corpo): reduz só a cabeça, presa no pescoço, na resolução da fonte
    h,w=q.shape[:2]; op=q[...,3]>0; ys=np.where(op.any(1))[0]; top=ys.min(); yc=int(top+(ys.max()-top)*corte)
    xs=np.where(op[yc])[0]; xc=int(xs.mean()) if len(xs) else w//2
    cab=Image.fromarray(q[:yc]); cw,ch=cab.size; nova=cab.resize((max(1,round(cw*f)),max(1,round(ch*f))),Image.LANCZOS)
    out=Image.fromarray(q.copy()); limpo=np.array(out); limpo[:yc]=0; out=Image.fromarray(limpo)
    out.alpha_composite(nova,(int(round(xc-xc*f)),yc-nova.size[1]))
    a=np.array(out); a[...,3]=np.where(a[...,3]>=128,255,0); return a
L={}
# corrida lateral (8)
c=[encolher_cabeca(q,0.80,0.42) for q in pecas(U+'53dd7c65-image.png',8)]; k=round(86*E)/float(np.median([q.shape[0] for q in c])); print('escala corrida',round(k,3),'(caminhada',round(K_REF,3),')'); L['correr_direita']=px(reduz(c,k)); L['correr_esquerda']=esp(L['correr_direita'])  # correndo ele fica ~90% da altura em pé
# corrida de frente, de costas e na diagonal de costas (folhas novas): cabeça encolhida até a largura da caminhada na mesma direção, altura 95% da caminhada
EC=G['encolher_cabeca']; MI=json.load(open('/home/claude/matraqueado/kat4-pixel/assets/purim/purim_mestre.json')); AI=np.array(Image.open('/home/claude/matraqueado/kat4-pixel/assets/purim/purim_mestre.png')); CW,CH=MI['celula']
def alt_ref(nome):
    r=MI['linhas'].index(nome); hs=[]
    for c in range(8):
        q=AI[r*CH:(r+1)*CH,c*CW:(c+1)*CW,3]>0; ys=np.where(q.any(1))[0]; hs.append(ys.max()-ys.min()+1)
    return float(np.median(hs))
for nome,arq,f,larg in [('frente','c441d222',0.62,0.85),('costas','2ea2d8f8',0.9,0.95),('diag_cd','4d340c3d',1.0,0.95)]:
    qs=[EC(q,f) for q in pecas(U+arq+'-image.png',8)]
    qs=[np.array(Image.fromarray(q,'RGBA').resize((max(1,round(q.shape[1]*larg)),q.shape[0]),Image.LANCZOS)) for q in qs]
    k=alt_ref(nome)*0.95/float(np.median([q.shape[0] for q in qs])); L['correr_'+nome]=px(reduz(qs,k))
L['correr_diag_ce']=esp(L['correr_diag_cd'])
# sentado (folha sem a banqueta): lado, costas, frente, diag frente, diag costas, lado respirando, costas respirando — cabeça do tamanho da caminhada
st=pecas(U+'39ceb50a-image.png',8,'grade')[:7]; k=k_cabeca(st[:1]+st[2:4]); st=px(reduz(st,k))
# nomes claros: perfil (de lado), frente, costas e 3/4 (frente_dir, costas_dir...); o lado esquerdo é o direito espelhado
L['sentado_perfil_dir']=[st[0],st[5]]; L['sentado_costas']=[st[1],st[6]]; L['sentado_frente']=[st[2]]; L['sentado_frente_dir']=[st[3]]; L['sentado_costas_dir']=[st[4]]
L['sentado_perfil_esq']=esp(L['sentado_perfil_dir']); L['sentado_frente_esq']=esp(L['sentado_frente_dir']); L['sentado_costas_esq']=esp(L['sentado_costas_dir'])
print('sentado escala',round(k,3),[q.shape for q in st])
# começar / parar / virar (grade 3x3)
g=pecas(U+'136bfbb3-image.png',9,'grade'); k=k_cabeca(g[:6]); g=px(reduz(g,k))
L['comecar_direita']=g[0:3]; L['parar_direita']=g[3:6]; L['virar_direita']=g[6:9]
L['comecar_esquerda']=esp(L['comecar_direita']); L['parar_esquerda']=esp(L['parar_direita']); L['virar_esquerda']=esp(L['virar_direita'])
# parado de frente animado (6) + versão piscando
f=pecas(U+'6b4524a0-image.png',6); k=ALT/max(q.shape[0] for q in f); L['parado_frente']=px(reduz(f,k)); L['parado_frente_pisca']=[piscar(q) for q in L['parado_frente']]
# pose parada diagonal costas-direita
d=pecas(U+'0d0299d1-image.png',1); k=ALT/d[0].shape[0]; L['pose_diag_cd']=px(reduz(d,k)); L['pose_diag_ce']=esp(L['pose_diag_cd'])
# corpo sem cauda (4) + caudas (3), mesma escala
t=pecas(U+'6197a1da-image.png',7); corpos,caudas=t[:4],t[4:]; k=ALT/max(q.shape[0] for q in corpos)
sc=px(reduz(corpos,k)); cd=px(reduz(caudas,k*0.8))  # a folha desenhou a cauda solta maior que no corpo
L['sem_cauda']=[sc[0],sc[1],sc[2],sc[2][:,::-1].copy(),sc[3],sc[3][:,::-1].copy()]  # frente, costas, direita, esquerda, diag_fd, diag_fe
L['caudas']=[cd[0],cd[1],cd[2],cd[0][:,::-1].copy(),cd[2][:,::-1].copy()]           # lado(sai pra esquerda), tras, tres4, lado espelhada, tres4 espelhada
# ---- âncoras: quadril no corpo e base da cauda (em px, relativos ao canto de baixo-esquerdo da imagem do sprite) ----
def quadril(q, lado):
    h,w=q.shape[:2]; y=int(h*0.53); xs=np.where(q[y,:,3]>0)[0]
    x={'centro':(xs.min()+xs.max())//2,'esq':xs.min()+4,'dir':xs.max()-4,'esq_meio':xs.min()+(xs.max()-xs.min())//3,'dir_meio':xs.max()-(xs.max()-xs.min())//3}[lado]
    return [int(x),int(h-y)]
def base(q):
    ys,xs=np.where(q[...,3]>0); topo=ys.min(); sel=ys<=topo+2; return [int(xs[sel].mean()),int(q.shape[0]-topo)]
QUAD=[quadril(L['sem_cauda'][0],'esq_meio'),quadril(L['sem_cauda'][1],'centro'),quadril(L['sem_cauda'][2],'esq'),quadril(L['sem_cauda'][3],'dir'),quadril(L['sem_cauda'][4],'esq_meio'),quadril(L['sem_cauda'][5],'dir_meio')]
BASE=[base(q) for q in L['caudas']]
ordem=list(L.keys()); W=max(q.shape[1] for l in L.values() for q in l)+4; H=max(q.shape[0] for l in L.values() for q in l); C=max(len(l) for l in L.values())
at=np.zeros((H*len(ordem),W*C,4),np.uint8); POS={}
for r,n in enumerate(ordem):
    POS[n]=[]
    for c,q in enumerate(L[n]):
        h,w=q.shape[:2]; x=c*W+(W-w)//2; at[r*H+H-h:r*H+H,x:x+w]=q; POS[n].append([x,r*H+H-h,w,h])
dest='/home/claude/matraqueado/kat4-pixel/assets/purim/'
Image.fromarray(at).save(dest+'purim_extras.png')
json.dump({'pos':POS,'quadril':QUAD,'base_cauda':BASE,'sem_cauda_ordem':['frente','costas','direita','esquerda','diag_fd','diag_fe'],
  'caudas_ordem':['lado','tras','tres4','lado_esp','tres4_esp'],'obs':'pos = [x, y, w, h] no atlas; âncoras em px a partir do canto de baixo-esquerdo do sprite'},open(dest+'purim_extras.json','w'),ensure_ascii=False)
big=Image.fromarray(at).resize((at.shape[1]*2,at.shape[0]*2),Image.NEAREST); bg=Image.new('RGBA',big.size,(40,26,18,255)); bg.alpha_composite(big); bg.save('/tmp/extras_ver.png')
print({n:len(l) for n,l in L.items()}, 'quadril',QUAD,'base',BASE)
