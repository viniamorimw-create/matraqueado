# extrai o index.html publicado para src/ separado por assunto (uma vez)
import re,os,unicodedata,shutil
S=open('/home/claude/site/index.html',encoding='utf-8').read()
os.makedirs('src/css',exist_ok=True);os.makedirs('src/js/jogo',exist_ok=True)
def slug(t):
    t=unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower()
    t=re.sub(r'[^a-z0-9]+','-',t).strip('-');return t[:40] or 'parte'
def secoes(txt,pat):
    L=txt.split('\n');cortes=[0]+[i for i,l in enumerate(L) if i>0 and re.match(pat,l)]
    out=[]
    for k,a in enumerate(cortes):
        b=cortes[k+1] if k+1<len(cortes) else len(L)
        parte='\n'.join(L[a:b])+('\n' if b<len(L) else '')
        m=re.search(r'[-=]{2,}\s*(.*?)\s*[-=]{2,}|/\*+\s*(.*?)\s*\*/|//\s*(.*)',L[a]) if k else None
        nome=slug(next((g for g in (m.groups() if m else []) if g),'') or 'inicio')
        out.append((nome,parte))
    return out
def grava(pasta,lista,ext):
    refs=[];usados={}
    for i,(n,t) in enumerate(lista):
        f='%s/%02d-%s.%s'%(pasta,i,n,ext);open('src/'+f,'w',encoding='utf-8').write(t);refs.append(f)
    return ''.join('@@inclui:%s@@'%f for f in refs)
# blocos reais (o comentário do topo tem <script>/<style> escritos como texto)
cmt=re.search(r'<!--.*?-->',S,re.S);ini=cmt.end()
blocos=[m for m in re.finditer(r'(<(script|style)[^>]*>)(.*?)(</\2>)',S[ini:],re.S)]
tpl=S[:ini];pos=ini;n=0
nomes={0:('css','estilo'),}
for m in blocos:
    a=ini+m.start(3);b=ini+m.end(3);tag=m.group(2);corpo=m.group(3)
    tpl+=S[pos:a]
    if tag=='style' and len(corpo)>50000:
        tpl+=grava('css',secoes(corpo,r'\s*/\*\s*[-=]{3,}'),'css')
    elif tag=='script' and len(corpo)>100000:
        tpl+=grava('js/jogo',secoes(corpo,r'\s*(/\*\s*[-=]{3,}|//\s*-{3,}|/\*\s*-{3,})'),'js')
    else:
        n+=1;nm={1:'pos-estilo',2:'x1-nucleo',3:'fila-extra',4:'url-tutorial',5:'perfis-password',6:'voltar',7:'precarga',8:'sw-registro'}.get(n,'bloco%d'%n)
        if tag=='style':nm='estilo-extra%d'%n
        f='js/%s.js'%nm if tag=='script' else 'css/%s.css'%nm
        open('src/'+f,'w',encoding='utf-8').write(corpo);tpl+='@@inclui:%s@@'%f
    pos=b
tpl+=S[pos:]
open('src/index.html','w',encoding='utf-8').write(tpl)
print('template',len(tpl))
