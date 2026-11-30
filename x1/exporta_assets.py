import json
# gera a versão com imagens em arquivos: /home/claude/site/index.html + /home/claude/site/assets/...
import re,hashlib,base64,io,os,shutil,collections
from PIL import Image
SRC='/home/claude/bozo/Matraqueado.html';OUT='/home/claude/site';A=OUT+'/assets'
shutil.rmtree(OUT,ignore_errors=True);os.makedirs(A)
s=open(SRC,encoding='utf-8').read()
pat=re.compile(r'data:image/([a-z0-9+.-]+);base64,([A-Za-z0-9+/=]+)')
D=lambda t:pat.sub('D',t)
PERS={'0':'rival1_vira-lata','1':'chefe1_coruja','2':'rival2_guaxinim','3':'rival3','4':'chefe_final_black-cat'}
SEL={'#inicio:not(.cfg):not(.so-menu)':'home/fundo','#ini-survival':'home/bt_noitada','#ini-cont':'home/bt_continuar','#ini-comecar':'home/bt_classico','#ini-tuto':'home/bt_tutorial','#ini-cfg':'home/bt_config',
     '#btn-sair':'ui/bt_sair','#btn-novo':'ui/bt_menu','h1.tit':'ui/placa_matraqueado','#dica':'ui/barra_dica','#placas':'ui/painel','#btn-rolar':'ui/bt_rolar','.tent':'ui/caixa_tentativas',
     '.cartela':'ui/cartela','.total':'ui/barra_total','.dica':'ui/barra_dica','.placa':'ui/fita','.pt-noite':'ui/quadro_noite','.pt-bonus':'ui/quadro_bonus','.qm-tit':'ui/quem_comeca','.tela.quem':'ui/quem_comeca'}
S2=[];P2={};_p=0;_o=0
for _m in pat.finditer(s):
    S2.append(s[_p:_m.start()]);_o+=_m.start()-_p;P2[_m.start()]=_o;S2.append('D');_o+=1;_p=_m.end()
S2.append(s[_p:]);S2=''.join(S2)
def nome(i):
    j=P2[i];ctx=S2[max(0,j-4000):j]
    m=re.search(r'--([a-z][\w-]*):url\($',ctx)
    if m:return 'ui/'+m.group(1)
    m=re.search(r'(\w+)Carrega\((\d+),\s*"$',ctx)
    if m:return {'spr':'rivais/expressoes_','chega':'rivais/chegada_'}.get(m.group(1),m.group(1)+'_')+PERS.get(m.group(2),m.group(2))
    m=re.search(r'(\w+)Carrega\(\s*"$',ctx)
    if m:return {'and':'cenario/figurantes','mesa':'cenario/mesa','fundo':'cenario/salao','maq':'caca_niquel/maquina'}.get(m.group(1),m.group(1))
    m=re.search(r'maq(\w+)\(\s*"(?:D",\s*")*$',ctx)
    if m:return 'caca_niquel/'+m.group(1).lower()+'_%d'%ctx[ctx.rfind('maq'+m.group(1)):].count('"D"')
    m=re.search(r'maqCarrega\("D",\s*"$',ctx)
    if m:return 'caca_niquel/simbolos'
    m=re.search(r'"(\w+)":\s*\{"w":\s*\d+,\s*"h":\s*\d+,\s*"fr":\s*\[((?:"D",\s*)*)"$',ctx)
    if m:return 'rivais/queda_%s/%02d'%(PERS.get(m.group(1),m.group(1)),m.group(2).count('"D"')+1)
    m=re.search(r'\{0:\{"w":\s*\d+,\s*"h":\s*\d+,\s*"fr":\s*\[((?:"D",\s*)*)"$',ctx)
    if m:return 'rivais/queda_%s/%02d'%(PERS['0'],m.group(1).count('"D"')+1)
    m=re.search(r'"th":\s*(\d+),\s*"src":\s*"D",\s*"open":\s*"$',ctx)
    if m:return 'garrafa/giro_aberta/%03d'%int(m.group(1))
    m=re.search(r'"th":\s*(\d+),\s*"src":\s*"$',ctx)
    if m:return 'garrafa/giro_fechada/%03d'%int(m.group(1))
    m=re.search(r'img:\[((?:"D",\s*)*)"$',ctx)
    if m:return 'garrafa/pressao_%d'%(m.group(1).count('"D"')+1)
    m=re.search(r'"(\w+)":\s*\[((?:\{"src":\s*"D"[^{}]*\},\s*)*)\{"src":\s*"$',ctx)
    if m:return 'patas/%s_%s'%(m.group(1),['fechada','aberta'][min(1,m.group(2).count('"src"'))])
    m=re.search(r'"(\w+)":\s*\{"b":\s*\{"src":\s*"$',ctx)
    if m:return 'personagens/%s_busto'%m.group(1)
    m=re.search(r'"(\w+)":\s*\{"b":\s*\{[^{}]*\},\s*"c":\s*\{"src":\s*"$',ctx)
    if m:return 'personagens/%s_corpo'%m.group(1)
    m=re.search(r'DADOS_ARTE=\{[^}]*"(\w+)":\s*"$',ctx)
    if m:return 'dados/'+m.group(1)
    m=re.search(r'id="([\w-]+)"[^>]*src="$',ctx)
    if m:return 'ui/'+m.group(1)
    m=re.search(r'@font-face',ctx[-80:])
    # seletor css
    m=re.search(r'([^{}]*)\{[^{}]*$',ctx)
    if m:
        sel=m.group(1).strip().split(',')[-1].strip().replace('\\n','')
        for k,v in SEL.items():
            if k in sel:
                suf=''
                if ':active' in sel:suf='_apertado'
                elif '::before' in sel or '::after' in sel or ' i' in sel or 'ico' in sel:suf='_icone'
                return v+suf
        return 'ui/'+re.sub(r'[^\w-]+','_',sel).strip('_').lower()[-30:]
    return 'img'
mapa={};usados=collections.Counter();saida=[];pos=0;n=0;lista=[]
for m in pat.finditer(s):
    tipo,b64=m.group(1),m.group(2);h=hashlib.md5(b64.encode()).hexdigest()
    if h not in mapa:
        base=nome(m.start());usados[base]+=1;nm=base if usados[base]==1 else '%s_%d'%(base,usados[base])
        raw=base64.b64decode(b64);os.makedirs(os.path.dirname(A+'/'+nm) or A,exist_ok=True)
        import unicodedata,re as _re;nm=_re.sub(r'[^A-Za-z0-9_/.-]','_',unicodedata.normalize('NFKD',nm).encode('ascii','ignore').decode())
        if tipo.startswith('svg'):fn=nm+'.svg';open(A+'/'+fn,'wb').write(raw)
        else:
            fn=nm+'.png';im=Image.open(io.BytesIO(raw))
            if im.mode not in ('RGBA','RGB','P','L','LA'):im=im.convert('RGBA')
            im.save(A+'/'+fn,format='PNG',optimize=True)
        mapa[h]='assets/'+fn+'?'+h[:8];lista.append(fn)
    saida.append(s[pos:m.start()]);saida.append(mapa[h]);pos=m.end();n+=1
saida.append(s[pos:]);t=''.join(saida)
# pré-carrega tudo logo no início (senão dados e ícones só baixam quando aparecem e a animação trava no celular)
pre='<script>(function(){var L=%s,P=window.__PRE=[];function vai(){L.forEach(function(u){var i=new Image();i.decoding="async";i.src=u;P.push(i)})}if(document.readyState==="complete")vai();else addEventListener("load",vai)})();</script>'%json.dumps(sorted(set(mapa.values())))
k=t.rindex('</body>');t=t[:k]+pre+t[k:]
open(OUT+'/index.html','w',encoding='utf-8').write(t)
print(n,'referências',len(mapa),'arquivos',round(len(t)/1e6,2),'MB html')
open('/tmp/lista_assets.txt','w').write('\n'.join(sorted(lista)))
