# mapa: os ícones de duelo (bomba) viram a garrafinha
import re,base64,io,json,os,tempfile
from gera_mapa_garrafa import gera
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
G=json.load(open('/home/claude/x1/garrafa_arte.json'))
d=tempfile.mkdtemp()
def arq(uri,n):
    f=os.path.join(d,n);open(f,'wb').write(base64.b64decode(uri.split(',',1)[1]));return f
for k,gi in [('duelo1',2),('duelo2',0)]:
    m=re.findall(r'--mp-'+k+r':url\((data:image/[a-z]+;base64,[A-Za-z0-9+/=]+)\)',s)
    assert len(set(m))==1,(k,len(m))
    src=arq(m[0],k+'.img');g=arq(G[gi],'g%d.img'%gi);dst=os.path.join(d,k+'.png')
    gera(src,dst,g)
    novo='data:image/png;base64,'+base64.b64encode(open(dst,'rb').read()).decode()
    s=s.replace(m[0],novo)
open(p,'w',encoding='utf-8').write(s);print('ok mapa')
