"""Publica as artes prontas: python3 fabrica/publica_arte.py artes_kat4.json
A arte entra em pecas/<id>.png e fica registrada em arte.json; gera.py nunca mais sobrescreve essa peça."""
import sys,json,io,os,base64
from PIL import Image
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
d=json.load(open(sys.argv[1]));assert d['formato']=='kat4-artes','arquivo errado'
cat=json.load(open(D+'catalogo.json'));por={p['id']:p for p in cat['pecas']};reg=json.load(open(D+'arte.json')) if os.path.exists(D+'arte.json') else {}
for a in d['pecas']:
    p=por.get(a['id'])
    if not p: print('ignorada (não existe):',a['id']);continue
    im=Image.open(io.BytesIO(base64.b64decode(a['png'].split(',')[1]))).convert('RGBA');assert im.size==(920,876),a['id']
    im.save(f"{D}pecas/{p['id']}.png",optimize=True)
    x={k:a[k] for k in('papeis','comOlhos','pelagem','arte','cor') if a.get(k) is not None};x.setdefault('cor',None);reg[p['id']]=x;p.update(x);print('publicada:',p['nome'],x['arte'])
json.dump(reg,open(D+'arte.json','w'),ensure_ascii=False,indent=1);json.dump(cat,open(D+'catalogo.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(reg),'de',len(cat['pecas']),'peças com arte final. Suba o número em V no index.html.')
