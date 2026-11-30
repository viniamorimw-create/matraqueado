import re, json
b = open('base.html', encoding='utf-8').read()
core = open('x1core.js', encoding='utf-8').read().replace('if(typeof module!=="undefined")module.exports=X1;\n', '')
G = '/home/claude/bozo/Matraqueado.html'
s = open('/home/claude/bozo/Matraqueado-antes-x1.html', encoding='utf-8').read()
assert 'id="x1"' not in s, "já integrado"

def rep(old, new, count=1):
    global s
    n = s.count(old); assert n == count, (n, old[:80]); s = s.replace(old, new)

# ---------- peças do protótipo ----------
css = re.search(r'<style>\n/\*FONTES\*/\n(.*?)</style>', b, re.S).group(1)
def r1(t, a, c):
    assert t.count(a) == 1, a[:60]
    return t.replace(a, c)
css = r1(css, ':root{', ':host{')
css = r1(css, 'html,body{height:100%;margin:0}\n', '')
css = r1(css, 'body{background:#050507;color:var(--creme);font-family:var(--f-corpo);font-size:14px;-webkit-tap-highlight-color:transparent;overflow:hidden}',
         ':host{position:fixed;inset:0;z-index:60;display:block;background:#050507;color:var(--creme);font-family:var(--f-corpo);font-size:14px;-webkit-tap-highlight-color:transparent;overflow:hidden}\n:host([hidden]){display:none}')
corpo = re.search(r'<body>\n(.*?)\n<script>\n/\*CORE\*/', b, re.S).group(1)
corpo = r1(corpo, '<span class="neon">KAT4</span>', '<button class="mini-btn px" id="btn-sair" type="button">Sair</button>')
js = re.search(r'<script>\n\(function\(\)\{\n"use strict";\n(.*?)\}\)\(\);\n</script>', b, re.S).group(1)
js = r1(js, 'function $(id){return document.getElementById(id)}\n', '')
i = js.index('/* ---------- som ---------- */'); j = js.index('function bip(')
js = js[:i] + '/* ---------- som (usa o áudio do jogo, então respeita o botão Som) ---------- */\nfunction audio(){return audioDoJogo()}\n' + js[j:]
js, n = re.subn(r'await espera\((\d+)\)', r'await espera(\1);if(f!==ficha)return', js); assert n >= 8, n
for nome in ('async function rolar(){', 'async function anotar(ci){', 'async function vezDele(){', 'async function confere(){'):
    js = r1(js, nome, nome + '\n  var f=ficha;')
js = r1(js, 'function novo(){\n', 'function novo(){\n  ficha++;                                     // invalida qualquer jogada antiga que ainda esteja em andamento\n')
js = r1(js, "setTimeout(function(){fim(quem===\"eu\"?\"ele\":\"eu\",true)},1500);", "var f=ficha;setTimeout(function(){if(f===ficha)fim(quem===\"eu\"?\"ele\":\"eu\",true)},1500);")
js = r1(js, 'somBoom();treme("treme");var f=$("flash");f.classList.remove("on");void f.offsetWidth;f.classList.add("on");',
        'somBoom();treme("treme");if(efeitosOk()){var fl=$("flash");fl.classList.remove("on");void fl.offsetWidth;fl.classList.add("on")}')
js = r1(js, 'function treme(c){var a=$("app");', 'function treme(c){if(!efeitosOk())return;var a=$("app");')
js = r1(js, '  requestAnimationFrame(desenhaCena);\n}', '  if(rodando)requestAnimationFrame(desenhaCena);\n}')
js = r1(js, 'X1.prepara();tema();novo();requestAnimationFrame(desenhaCena);\n', '''$("btn-sair").addEventListener("click",fechar);
function abrir(){host.hidden=false;X1.prepara();tema();novo();if(!rodando){rodando=true;CENA.ult=0;requestAnimationFrame(desenhaCena)}}
function fechar(){ficha++;rodando=false;host.hidden=true}
return {abrir:abrir,fechar:fechar};
''')
js = re.sub(r'window\.X1J=\{[^\n]*\n', '', js)
assert 'X1J' not in js

modulo = '''/* ---------- MODO X1 (duelo com bomba) ----------
   Vive numa tela própria, isolada do resto do jogo (shadow DOM): o visual e os nomes daqui não se misturam com os do jogo.
   Regras: cada um com a sua cartela; um joga, dá o tapa e a bomba gira para o outro. Depois que os dois jogam, a bomba confere
   a diferença de pontos: passou do limite (LIMITES: começa em 60 e cai 5 por rodada), estoura em quem está atrás. 8 rodadas.
   O cérebro do adversário e a pontuação estão no objeto X1 (script anterior). Ainda sem relíquias, maldições ou itens. */
var X1UI=(function(audioDoJogo,efeitosOk){
var host=document.getElementById("x1"),raiz=host.attachShadow({mode:"open"}),ficha=0,rodando=false;
raiz.innerHTML=''' + json.dumps('<style>' + css + '</style>' + corpo, ensure_ascii=False) + ''';
function $(id){return raiz.getElementById(id)}
''' + js + '''})(audio,fxOk);

'''

# ---------- encaixe no jogo ----------
i = s.rindex('<script>')
s = s[:i] + '<div id="x1" hidden></div>\n\n<script>\n' + core + '</script>\n' + s[i:]
rep('pintaPano();pintaEnfeites();faixaInicia();', modulo + 'pintaPano();pintaEnfeites();faixaInicia();')
rep('''    <button class="opc px cont" id="ini-cont"''', '''    <button class="rolar px modo xu" id="ini-x1" type="button">MODO X1<small>duelo com bomba, 8 rodadas</small></button>
    <button class="opc px cont" id="ini-cont"''')
rep('$("ini-cont").addEventListener("click",continuar);', '$("ini-cont").addEventListener("click",continuar);\n$("ini-x1").addEventListener("click",function(){X1UI.abrir()});')
CSSX1 = ('''
/* ---------- botão do Modo X1 no menu ---------- */
.rolar.modo.xu{background:var(--preto);color:#ffb347;border-color:var(--preto);box-shadow:inset 0 0 0 3px var(--neon);text-shadow:2px 2px 0 #000}
.rolar.modo.xu small{color:var(--osso);text-shadow:none}

/* ---------- plaquinha de madeira "Matraqueado" (recorte da arte do jogo): título da tela inicial, do cabeçalho e do X1 ---------- */
:root{--placa:url(data:image/png;base64,''' + open('placa.b64').read().strip() + ''')}
h1.tit{flex:1;min-width:0;height:36px;font-size:0;background:var(--placa) center/contain no-repeat}
.capa{background:var(--preto)}
.capa .tit{height:0;padding:0 0 17.5%;margin:8px 10px 10px;font-size:0;background:var(--placa) center/contain no-repeat}
@media (max-height:620px){h1.tit{height:30px}}
/* a barra do cabeçalho fica escura, para a placa de madeira aparecer */
.topo{background:var(--preto);box-shadow:inset 0 0 0 2px #3a0d12}
.topo .mini-btn{border-color:var(--ouro)}
</style>''')
k = s.index('</style>'); assert k < s.index('<body'); s = s[:k] + CSSX1 + s[k+8:]
rep('''      <h3>Modo Survival</h3>''', '''      <h3>Modo X1</h3>
      <ul>
        <li>Duelo contra um adversário, cada um com a sua cartela. Você joga, dá o tapa e a bomba gira para ele.</li>
        <li>Depois que os dois jogam, a bomba confere a diferença de pontos. Passou do limite, estoura em quem está atrás.</li>
        <li>O limite começa em 60 e cai 5 por rodada. São 8 rodadas; se a bomba não estourar, escapa quem estiver na frente.</li>
      </ul>
      <h3>Modo Survival</h3>''')
rep('''VISUAL (KAT4 House)''', '''MODO X1 (terceiro modo)
- Duelo com bomba contra um adversário que joga sozinho. Fica numa tela própria (bloco "MODO X1" no script principal e o
  objeto X1 no script anterior). A partida do X1 não fica salva e não aparece em "Continuar partida".

VISUAL (KAT4 House)''')
open(G, 'w', encoding='utf-8').write(s)
scripts = re.findall(r'<script>(.*?)</script>', s, re.S)
print(len(s), len(scripts))
for k, t in enumerate(scripts): open('g%d.js' % k, 'w', encoding='utf-8').write(t)
