# Mesa de treino: banner do barman + botão destacado no topo da seleção; Balcão vira botão fino embaixo
import io,base64
from PIL import Image
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s;assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
im=Image.open('/home/claude/arte/treino/banner_treino.png').convert('RGB');im=im.resize((1200,round(1200*im.height/im.width)),Image.LANCZOS)
b=io.BytesIO();im.save(b,'JPEG',quality=86);uri='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
rep('<div class="inicio" id="treino" hidden><div class="col">\n','<div class="inicio" id="treino" hidden><div class="col">\n<div class="bc-banner tr-banner" role="img" aria-label="O barman na mesa de treino"></div>\n')
rep('<button class="rolar px opc" id="ps-balcao" type="button">BALCÃO</button>','')
rep('<div class="ps-extras"><button class="px" id="ps-treino" type="button">Mesa de treino</button>','<div class="ps-grandes"><button class="rolar px opc" id="ps-treino" type="button">MESA DE TREINO</button><button class="rolar px opc" id="ps-balcao" type="button">BALCÃO</button></div><div class="ps-extras">')
rep('<small>O barman ensina. Melhore a habilidade de cada personagem.</small>','<small>Puxa uma cadeira. O Jasper vai te mostrar uns macetes.</small>')
rep('aria-label="O barman na mesa de treino"','aria-label="Jasper, o barman, na mesa de treino"')
css=""":root{--ui-treino:url(%s)}
#treino .tr-banner{background-image:var(--ui-treino);aspect-ratio:2098/749}
.ps-grandes{display:flex;gap:8px;margin-top:8px}
#perso .ps-grandes #ps-treino#ps-treino.rolar,#perso .ps-grandes #ps-balcao#ps-balcao.rolar{flex:1 1 0!important;width:auto!important;max-width:none!important;min-width:0!important;min-height:50px!important;height:50px!important;margin:0!important;padding:0 4px!important;font-size:18px!important;letter-spacing:1px!important;display:flex!important;align-items:center!important;justify-content:center!important;text-align:center!important;white-space:nowrap}
#perso .ps-grandes .rolar::after{display:none!important}
#perso .ps-perfil{justify-content:center!important}
"""%uri
i=s.index('</style>');s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s);print('ok treino banner')
