# Troca as referências antigas à bomba pela garrafa
import io,base64
from PIL import Image
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s;assert s.count(a)>=1,a[:70];s=s.replace(a,b)
rep('nome:"Pavio longo"','nome:"Tampa firme"')
rep('com uma bomba que explode em quem fica muito para trás','com uma garrafa que estoura em quem fica muito para trás')
rep('No duelo, vitória dá bronze e a bomba estourando no rival dá prata.','No duelo, vitória dá bronze e a garrafa estourando no rival dá prata.')
rep('a bomba confere a diferença de pontos: passou do limite, estoura em quem está atrás. Se não estourar antes, no fim vem o último tapa: a bomba vai para quem terminou atrás e detona.',
    'a garrafa confere a diferença de pontos: passou do limite, estoura em quem está atrás. Se não estourar antes, no fim vem o último tapa: a garrafa estoura em quem terminou atrás.')
rep('turbinada se a bomba estourar do outro lado','turbinada se a garrafa estourar do outro lado')
rep('Você joga, dá o tapa e a bomba gira para ele.','Você joga, dá o tapa e a garrafa aponta pra ele.')
rep('Depois que os dois jogam, a bomba confere a <b>diferença de pontos</b>','Depois que os dois jogam, a garrafa confere a <b>diferença de pontos</b>')
rep('O pavio encurta junto.','A garrafa fica mais agitada.')
rep("a bomba vai para quem terminou atrás e detona'","a garrafa estoura em quem terminou atrás'")
rep('"A bomba confere a diferença depois de cada rodada','"A garrafa confere a diferença depois de cada rodada')
rep('e a bomba detonou do lado de "+nomeR()+"."','e a garrafa estourou na cara de "+nomeR()+"."')
rep('e a bomba detonou na sua mão."','e a garrafa estourou na sua cara."')
rep('rodadas acabaram empatadas. A bomba falhou.','rodadas acabaram empatadas. A garrafa não estourou.')
rep('"A bomba estourou do outro lado: <b>máquina de PRATA!</b>"','"A garrafa estourou do outro lado: <b>máquina de PRATA!</b>"')
rep('"A bomba estourou na sua mão."','"A garrafa estourou na sua cara."')
rep('com o adversário do outro lado e a bomba no meio','com o adversário do outro lado e a garrafa no meio')
im=Image.open('/home/claude/arte/icones_balcao/dados_dourados_garrafa.png').convert('RGBA').resize((96,96),Image.NEAREST)
b=io.BytesIO();im.save(b,'PNG',optimize=True)
css=':root{--vt-pavio:url(data:image/png;base64,%s)}\n'%base64.b64encode(b.getvalue()).decode()
i=s.index('</style>');s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s);print('ok sem bomba')
