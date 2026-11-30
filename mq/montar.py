# Monta o jogo: junta src/ num index.html único, atualiza a versão das imagens e o service worker.
# Uso: python3 montar.py   (saída em ../site, que é o que vai para o GitHub Pages)
import re,os,hashlib,json,shutil,sys
R=os.path.dirname(os.path.abspath(__file__));SRC=R+'/src';PUB=R+'/publico';OUT=sys.argv[1] if len(sys.argv)>1 else '/home/claude/site'
def inclui(t):return re.sub(r'@@inclui:([^@]+)@@',lambda m:open(SRC+'/'+m.group(1),encoding='utf-8').read(),t)
h=inclui(open(SRC+'/index.html',encoding='utf-8').read())
assert '@@inclui' not in h
# imagens: ?hash = conteúdo do arquivo (troca a imagem -> o navegador baixa a nova)
def hs(m):
    f=PUB+'/'+m.group(1)
    return m.group(1)+'?'+hashlib.md5(open(f,'rb').read()).hexdigest()[:8] if os.path.exists(f) else m.group(0)
h=re.sub(r'(assets/[A-Za-z0-9_./-]+\.(?:png|svg|jpg|webp))\?[0-9a-f]{8}',hs,h)
# copia os arquivos públicos
os.makedirs(OUT,exist_ok=True)
for raiz,_,fs in os.walk(PUB):
    for f in fs:
        a=os.path.join(raiz,f);b=os.path.join(OUT,os.path.relpath(a,PUB));os.makedirs(os.path.dirname(b),exist_ok=True);shutil.copy2(a,b)
open(OUT+'/index.html','w',encoding='utf-8').write(h)
# service worker (offline)
assets=sorted(set(re.findall(r'assets/[A-Za-z0-9_./-]+\.(?:png|svg|jpg|webp)\?[0-9a-f]{8}',h)))
cut=open(PUB+'/cutscene.html',encoding='utf-8').read() if os.path.exists(PUB+'/cutscene.html') else ''
ver=hashlib.md5((h+cut).encode()).hexdigest()[:10]
sw=open(SRC+'/sw.template.js',encoding='utf-8').read().replace('@@VERSAO@@',ver).replace('@@ARQUIVOS@@',json.dumps(['./','manifest.webmanifest','icon-192.png','icon-512.png']+assets))
open(OUT+'/sw.js','w').write(sw)
print('montado',OUT,'versão',ver,len(assets),'imagens')
