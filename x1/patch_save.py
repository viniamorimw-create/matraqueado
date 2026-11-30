#!/usr/bin/env python3
# Noitada: save e progressão. Perfil (nome + estatísticas), fichas ganhas em toda noitada, Balcão do Black Cat com vantagens fixas,
# segunda chance e código de backup. Tudo no localStorage ("matraq-save-v1"); personagens liberados continuam em "matraq-perso-v1".
p = '/home/claude/bozo/Matraqueado-antes-x1.html'
s = open(p, encoding='utf-8').read()
def r1(a, c):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, c)

CSS = r'''
/* ---------- perfil e Balcão do Black Cat ---------- */
.ps-perfil{display:flex;align-items:center;gap:8px;background:#160b0e;border:3px solid #4a2a1a;box-shadow:inset 0 0 0 2px #000;padding:6px 8px}
.ps-perfil label{font-size:15px;color:#c9b48a}
.ps-perfil input{flex:1;min-width:70px;width:0;font:inherit;font-size:18px;background:#24130f;color:#fff2c8;border:2px solid #6b3a22;padding:4px 6px}
.ps-fichas{font-size:20px;color:#e3b341;white-space:nowrap}
.ps-fichas i,.bc-fichas i{display:inline-block;width:14px;height:14px;margin-right:4px;vertical-align:-1px;border-radius:50%;
  background:radial-gradient(circle at 40% 35%,#ffe59a 0 25%,#e3b341 26% 60%,#9a6a1c 61%);box-shadow:0 0 0 2px #3a1a08}
#perso #ps-balcao{flex:none;width:auto!important;min-width:0!important;font-size:16px!important;padding:6px 8px!important;margin:0!important}
#balcao{background:radial-gradient(ellipse at 50% 20%,#2c1a12 0%,#140b0b 65%,#0b0607 100%)!important;z-index:32}
#balcao .col{gap:10px;max-width:420px}
.bc-topo{display:flex;align-items:center;justify-content:space-between;gap:8px}
.bc-tit{margin:0;font-size:24px;line-height:1.2;padding-top:4px;color:#f1d9a8;text-shadow:0 2px 0 #000}
.bc-tit small{display:block;font-size:15px;color:#c9b48a;margin-top:4px}
.bc-fichas{font-size:26px;color:#e3b341;white-space:nowrap}
.bc-lista{display:flex;flex-direction:column;gap:6px}
.bc-item{display:grid;grid-template-columns:1fr auto;gap:2px 10px;align-items:center;background:linear-gradient(#2a1418,#1a0d10);
  border:3px solid #5a3220;box-shadow:inset 0 0 0 2px #000;padding:8px 10px;color:#e8d6b0}
.bc-item.max{border-color:#8a6a2a}
.bc-nome{font-size:19px;color:#fff2c8}
.bc-desc{grid-column:1;font-size:15px;line-height:1.15}
.bc-nv{display:flex;gap:3px;margin-top:3px}
.bc-nv b{width:12px;height:8px;background:#3a2018;box-shadow:inset 0 0 0 1px #000}
.bc-nv b.on{background:#e3b341}
.bc-item button{grid-row:1/4;grid-column:2;min-width:78px;font-size:18px!important;padding:8px 8px!important}
.bc-item button::after,#perso #ps-balcao::after,.bc-bk button::after,#bc-voltar::after{display:none!important}
.bc-item button{min-width:0!important;width:auto!important;white-space:nowrap}
.bc-item button[disabled]{opacity:.45;filter:grayscale(.6)}
.bc-caixa{background:#160b0e;border:3px solid #4a2a1a;box-shadow:inset 0 0 0 2px #000;padding:8px 10px;color:#e8d6b0;font-size:16px;line-height:1.3}
.bc-caixa h3{margin:0 0 4px;font-size:18px;color:#f1d9a8}
.bc-stats{display:grid;grid-template-columns:1fr 1fr;gap:2px 10px}
.bc-stats b{color:#fff2c8}
.bc-bk{display:flex;gap:6px;margin-top:6px}
.bc-bk button{flex:1 1 0;width:auto!important;min-width:0!important;font-size:15px!important;padding:8px 4px!important;margin:0!important}
#bc-cod{width:100%;min-height:70px;margin-top:6px;font:12px/1.2 monospace;background:#0d0709;color:#f1d9a8;border:2px solid #6b3a22;word-break:break-all}
#bc-msg{min-height:18px;color:#e3b341;font-size:15px;margin-top:4px}
@keyframes bc-ok{0%{transform:scale(1)}40%{transform:scale(1.05);border-color:#e3b341}100%{transform:scale(1)}}
.bc-item.comprou{animation:bc-ok .45s ease-out}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]

# tela de escolha: nome do jogador, fichas e botão do balcão
r1('<h2 class="ps-tit px">ESCOLHA SEU PERSONAGEM</h2>',
   '<h2 class="ps-tit px">ESCOLHA SEU PERSONAGEM</h2>'
   '<div class="ps-perfil"><label class="px" for="ps-nomej">Jogador</label><input id="ps-nomej" maxlength="14" autocomplete="off" placeholder="Seu nome">'
   '<span class="ps-fichas px" id="ps-fichas"></span><button class="rolar px opc" id="ps-balcao" type="button">BALCÃO</button></div>')
# tela do balcão
r1('<div class="inicio" id="perso" hidden>',
   '<div class="inicio" id="balcao" hidden><div class="col">'
   '<div class="bc-topo"><h2 class="bc-tit px">BALCÃO DO BLACK CAT<small>Vantagens fixas, para todas as noitadas.</small></h2><span class="bc-fichas px" id="bc-fichas"></span></div>'
   '<div class="bc-lista" id="bc-lista"></div>'
   '<div class="bc-caixa"><h3 class="px" id="bc-nome"></h3><div class="bc-stats" id="bc-stats"></div></div>'
   '<div class="bc-caixa"><h3 class="px">Levar para outro aparelho</h3>O progresso fica salvo neste navegador. Copie o código e cole no outro aparelho.'
   '<div class="bc-bk"><button class="rolar px opc" id="bc-copia" type="button">COPIAR CÓDIGO</button><button class="rolar px opc" id="bc-cola" type="button">COLAR CÓDIGO</button></div>'
   '<div id="bc-colar" hidden><textarea id="bc-cod" placeholder="Cole aqui o código"></textarea><div class="bc-bk"><button class="rolar px" id="bc-importa" type="button">CARREGAR</button></div></div>'
   '<div id="bc-msg"></div></div>'
   '<button class="rolar px" id="bc-voltar" type="button">VOLTAR</button>'
   '</div></div>\n<div class="inicio" id="perso" hidden>')

JS = r'''
// ---------- save da Noitada: perfil, fichas e Balcão do Black Cat ----------
var SAVE_K="matraq-save-v1";
var UPG=[
  {id:"meta",nome:"Meta mais leve",preco:[6,10,15,20,25],desc:function(n){return n?"Metas "+(2*n)+"% menores.":"Metas 2% menores por nível."}},
  {id:"pavio",nome:"Pavio longo",preco:[8,14,20],desc:function(n){return n?"Nos duelos, a garrafa aguenta +"+(5*n)+" pontos.":"Nos duelos, a garrafa aguenta +5 pontos por nível."}},
  {id:"gorj",nome:"Gorjeta maior",preco:[4,8,12],desc:function(n){return n?"A gorjeta da casa dá +"+(2*n)+" pontos a mais.":"+2 pontos na gorjeta da casa por nível."}},
  {id:"benc",nome:"Bênção de entrada",preco:[10,20],desc:function(n){return n===2?"Começa com 2 bênçãos comuns.":n?"Começa com 1 bênção comum (próximo nível: 2).":"Começa a noitada com 1 bênção comum (depois 2)."}},
  {id:"item",nome:"Item no bolso",preco:[12],desc:function(){return "Começa a noitada com 1 item comum ou incomum."}},
  {id:"chance",nome:"Segunda chance",preco:[30],desc:function(){return "Uma vez por noitada, perdeu uma fase ou duelo? Joga de novo do começo dela."}}];
function lerSave(){var d=null;try{d=JSON.parse(localStorage.getItem(SAVE_K))}catch(e){}
  d=d&&typeof d==="object"?d:{};d.v=1;d.fichas=d.fichas|0;d.nv=d.nv||{};d.st=d.st||{};
  ["noitadas","vitorias","duelos","fases","ganhas"].forEach(function(k){d.st[k]=d.st[k]|0});
  if(typeof d.nome!=="string")d.nome=(lerNomes()[0]||"");return d}
function gravaSave(d){try{localStorage.setItem(SAVE_K,JSON.stringify(d))}catch(e){}}
function nivel(id){return (lerSave().nv[id]|0)}
function ganhaFichas(n,motivo){   // credita na hora (sair no meio da noitada não perde o que já ganhou)
  if(!n)return;var d=lerSave();d.fichas+=n;d.st.ganhas+=n;gravaSave(d);if(R)R.fichas=(R.fichas||0)+n;
}
function contaSt(k,n){var d=lerSave();d.st[k]=(d.st[k]|0)+(n||1);gravaSave(d)}
function fichasTxt(n){return '<i></i>'+n}
function psPerfil(){var d=lerSave();$("ps-nomej").value=d.nome;$("ps-fichas").innerHTML=fichasTxt(d.fichas)}
$("ps-nomej").addEventListener("change",function(){var d=lerSave();d.nome=this.value.trim().slice(0,14);gravaSave(d)});
$("ps-balcao").addEventListener("click",function(){var d=lerSave();d.nome=$("ps-nomej").value.trim().slice(0,14);gravaSave(d);abreBalcao()});
function abreBalcao(){$("bc-colar").hidden=true;$("bc-msg").textContent="";pintaBalcao();$("balcao").hidden=false;$("balcao").scrollTop=0}
function pintaBalcao(ok){
  var d=lerSave();$("bc-fichas").innerHTML=fichasTxt(d.fichas);
  $("bc-lista").innerHTML=UPG.map(function(u){
    var n=d.nv[u.id]|0,max=u.preco.length,pr=u.preco[n],pips="";
    for(var k=0;k<max;k++)pips+='<b'+(k<n?' class="on"':'')+'></b>';
    return '<div class="bc-item'+(n>=max?' max':'')+(ok===u.id?' comprou':'')+'"><div class="bc-nome px">'+u.nome+'</div><div class="bc-desc">'+u.desc(n)+'</div><div class="bc-nv">'+pips+'</div>'+
      (n>=max?'<button type="button" class="rolar px opc" disabled>MÁX.</button>':'<button type="button" class="rolar px" data-upg="'+u.id+'"'+(d.fichas<pr?' disabled':'')+'><i style="font-style:normal">'+pr+'</i> fichas</button>')+'</div>';
  }).join("");
  $("bc-nome").textContent=(d.nome||"Jogador")+": suas noitadas";
  var st=d.st;
  $("bc-stats").innerHTML='<span>Noitadas: <b>'+st.noitadas+'</b></span><span>Vitórias: <b>'+st.vitorias+'</b></span>'+
    '<span>Melhor: <b>'+melhor()+' de '+FASES+'</b></span><span>Duelos vencidos: <b>'+st.duelos+'</b></span>'+
    '<span>Fases vencidas: <b>'+st.fases+'</b></span><span>Fichas ganhas: <b>'+st.ganhas+'</b></span>';
}
$("bc-lista").addEventListener("click",function(e){
  var b=e.target.closest("[data-upg]");if(!b||b.disabled)return;
  var id=b.getAttribute("data-upg"),u=UPG.filter(function(x){return x.id===id})[0],d=lerSave(),n=d.nv[id]|0,pr=u.preco[n];
  if(pr==null||d.fichas<pr)return;
  d.fichas-=pr;d.nv[id]=n+1;gravaSave(d);somAnota(1);
  var o=centro(b);particulas(o.x,o.y,22,["#e3b341","#fff6dc"],{v:220});pintaBalcao(id);psPerfil();
});
$("bc-voltar").addEventListener("click",function(){$("balcao").hidden=true;psPerfil()});
// código de backup: save + personagens liberados + melhor noitada
function codigoSave(){
  var o={s:lerSave(),p:null,m:melhor()};try{o.p=JSON.parse(localStorage.getItem("matraq-perso-v1"))}catch(e){}
  return "MTQ1-"+btoa(unescape(encodeURIComponent(JSON.stringify(o))));
}
$("bc-copia").addEventListener("click",function(){
  var c=codigoSave(),msg=$("bc-msg");
  function mostra(){$("bc-colar").hidden=false;$("bc-cod").value=c;$("bc-cod").select();msg.textContent="Copie o código acima."}
  mostra();
  if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(c).then(function(){msg.textContent="Código copiado. No outro aparelho, toque em COLAR CÓDIGO."},function(){});
});
$("bc-cola").addEventListener("click",function(){$("bc-colar").hidden=false;$("bc-cod").value="";$("bc-cod").focus();$("bc-msg").textContent=""});
$("bc-importa").addEventListener("click",function(){
  var t=$("bc-cod").value.trim().replace(/\s+/g,""),msg=$("bc-msg");
  try{
    if(t.indexOf("MTQ1-")!==0)throw 0;
    var o=JSON.parse(decodeURIComponent(escape(atob(t.slice(5)))));if(!o||!o.s||typeof o.s!=="object")throw 0;
    gravaSave(o.s);if(o.p)localStorage.setItem("matraq-perso-v1",JSON.stringify(o.p));
    if(o.m>melhor())localStorage.setItem("general5-surv-melhor",String(o.m));
    msg.textContent="Progresso carregado!";somFim();pintaBalcao();psPerfil();
  }catch(e){msg.textContent="Código inválido. Confira se copiou inteiro.";somAnota(0)}
});
// ganchos para os testes automáticos
window.MQT={get R(){return R},get S(){return S},fimDeFase:function(){fimDeFase()},encerra:function(v,p){encerraRun(v,p)}};
// segunda chance: guarda a noitada no começo de cada fase
function guardaInicioFase(){if(!R)return;var r=Object.assign({},R);delete r.snap;R.snap=JSON.stringify({R:r,S:S})}
function usaSegundaChance(){
  if(!R||!R.snap||R.chanceUsada||!nivel("chance"))return false;
  var o=JSON.parse(R.snap);R=o.R;S=o.S;R.chanceUsada=true;R.snap=null;recalcMods();guardaInicioFase();R.snap=null;
  vendo=0;modoItem=-1;desenha();salvaRun();
  abrePainel("Segunda chance!",["O Black Cat dá mais uma rodada por conta da casa: a fase "+R.fase+" recomeça do início.","Só vale uma vez por noitada."],
    [{txt:"JOGAR DE NOVO",cb:function(){abrePainelFase()}}]);
  return true;
}
'''
r1('$("ini-cont").addEventListener("click",continuar);', '$("ini-cont").addEventListener("click",continuar);\n' + JS)

# escolha mostra o perfil
r1('$("perso").hidden=false;psFila()', 'psPerfil();$("perso").hidden=false;psFila()')
r1('try{localStorage.setItem("matraq-perso-ult",PS.sel)}catch(e){}',
   'try{localStorage.setItem("matraq-perso-ult",PS.sel)}catch(e){}var dsv=lerSave();dsv.nome=$("ps-nomej").value.trim().slice(0,14);gravaSave(dsv);')

# começo da noitada: estatística, bênçãos e item de entrada
r1('''  if(R.perso==="onca"){''', '''  contaSt("noitadas");R.fichas=0;
  (function(){var nb=nivel("benc"),com=BONUS.filter(function(b){return b.t==="rel"&&b.r==="c"&&R.relics.indexOf(b.id)<0});
    for(var k=0;k<nb&&com.length;k++){var j=Math.floor(Math.random()*com.length);R.relics.push(com[j].id);com.splice(j,1)}
    if(nivel("item")){var its=BONUS.filter(function(b){return b.t==="item"&&(b.r==="c"||b.r==="i")});R.itens.push(its[Math.floor(Math.random()*its.length)].id)}})();
  if(R.perso==="onca"){''')
# snapshot no começo de cada fase
r1('''  vendo=0;modoItem=-1;
  desenha();salvaRun();
  if(mostra)abrePainelFase();''', '''  vendo=0;modoItem=-1;guardaInicioFase();
  desenha();salvaRun();
  if(mostra)abrePainelFase();''')
# meta mais leve
r1('  m*=AJ_META[R.fase-1]||1;\n', '  m*=AJ_META[R.fase-1]||1;\n  m*=1-.02*nivel("meta");   // balcão: meta mais leve\n')
# pavio longo
r1('var out=[],i,x=temPerso("capivara")?10:0;', 'var out=[],i,x=(temPerso("capivara")?10:0)+5*nivel("pavio");')
# gorjeta maior
r1('if(R.estado!=="passou"){var nv=Math.max(0,nivelMaq(pts));R.gorjCasa=GORJ_CASA[nv];R.credProx=(R.credProx||0)+R.gorjCasa}',
   'if(R.estado!=="passou"){var nv=Math.max(0,nivelMaq(pts));R.gorjNv=nv;R.gorjCasa=GORJ_CASA[nv]+2*nivel("gorj");R.credProx=(R.credProx||0)+R.gorjCasa}')
r1('(gj>GORJ_CASA[0]?" ("+MAQ_NOME[GORJ_CASA.indexOf(gj)].toLowerCase()+")":"")', '(R.gorjNv>0?" ("+MAQ_NOME[R.gorjNv].toLowerCase()+")":"")')

# fichas: fase de meta vencida (+1), duelo vencido (+3, +2 se a bomba estourou no adversário), noitada vencida (+10)
r1('''    if(pts<R.alvo)encerraRun(false,pts);
    else if(R.fase>=FASES)encerraRun(true,pts);''', '''    if(pts<R.alvo){encerraRun(false,pts);return}
    if(R.fichaFase!==R.fase){R.fichaFase=R.fase;ganhaFichas(1);contaSt("fases")}
    if(R.fase>=FASES)encerraRun(true,pts);''')
r1('''  if(!res.vence)encerraRun(false,res.eu);
  else if(R.fase>=FASES)encerraRun(true,res.eu);''', '''  if(res.vence){ganhaFichas(3+(res.bomba?2:0));contaSt("duelos");contaSt("fases")}
  if(!res.vence)encerraRun(false,res.eu);
  else if(R.fase>=FASES)encerraRun(true,res.eu);''')
# fim: segunda chance antes de encerrar; fichas e vitórias no painel final
r1('''function encerraRun(venceu,pts){
  var feitas=venceu?FASES:R.fase-1;''', '''function encerraRun(venceu,pts){
  if(!venceu&&usaSegundaChance()){somAnota(0);clarao("#4a0c0c");tremer(2);return}
  if(venceu){ganhaFichas(10);contaSt("vitorias")}
  var feitas=venceu?FASES:R.fase-1;''')
r1('''    "Bônus: "+listaBonus()+"."].filter(Boolean),''', '''    "Bônus: "+listaBonus()+".",
    '<b style="color:#c98a1a">Fichas nesta noitada: +'+(R.fichas||0)+'</b> (total '+lerSave().fichas+'). Gaste no Balcão do Black Cat, na tela de personagens.'].filter(Boolean),''')
# tela inicial: o botão da noitada mostra o perfil
r1('''function abrirInicio(cont,soMenu){''', '''function pintaPerfilInicio(){var d=lerSave(),sm=document.querySelector("#ini-survival small");if(!sm)return;
  sm.textContent=d.st.noitadas?(d.nome||"Jogador")+" · "+d.fichas+" fichas · melhor "+melhor()+"/"+FASES:"15 fases: metas, duelos e chefes"}
function abrirInicio(cont,soMenu){pintaPerfilInicio();''')
open(p, 'w', encoding='utf-8').write(s); print('ok')
