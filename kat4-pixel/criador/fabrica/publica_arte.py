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
    im=Image.open(io.BytesIO(base64.b64decode(a['png'].split(',')[1]))).convert('RGBA');assert im.size in((920,1460),(920,876)),a['id']
    if im.size[1]==876: n=Image.new('RGBA',(920,1460));n.paste(im,(0,0));n.paste(im.crop((0,0,920,584)),(0,876));im=n   # arte sem corrida: usa os quadros de andar
    im.save(f"{D}pecas/{p['id']}.png",optimize=True)
    x={k:a[k] for k in('papeis','comOlhos','pelagem','arte','cor') if a.get(k) is not None};x.setdefault('cor',None);reg[p['id']]=x;p.update(x);print('publicada:',p['nome'],x['arte'])
json.dump(reg,open(D+'arte.json','w'),ensure_ascii=False,indent=1);json.dump(cat,open(D+'catalogo.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(reg),'de',len(cat['pecas']),'peças com arte final. Suba o número em V no index.html.')
