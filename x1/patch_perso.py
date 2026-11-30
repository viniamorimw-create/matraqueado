#!/usr/bin/env python3
# Noitada: personagens jogáveis (arte em /home/claude/arte/perso.py). Tela de escolha antes da noitada,
# 3 liberados (capivara, tamanduá, arara) e 2 bloqueados (lobo-guará: vencer o duelo da fase 10; onça: vencer uma noitada).
# Cada um tem uma vantagem fixa.
import json
p = '/home/claude/bozo/Matraqueado-antes-x1.html'
s = open(p, encoding='utf-8').read()
A = json.load(open('/home/claude/x1/perso_arte.json'))
def r1(a, c):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, c)

CSS = r'''
/* ---------- escolha de personagem (Noitada) ---------- */
#perso{background:radial-gradient(ellipse at 50% 30%,#3a1d22 0%,#1a0e12 60%,#0d0709 100%)!important;z-index:31}
#perso .col{gap:10px;max-width:400px}
.ps-tit{font-family:inherit;text-align:center;color:#f1d9a8;font-size:26px;letter-spacing:1px;text-shadow:0 2px 0 #000;margin:0}
.ps-palco{position:relative;display:grid;grid-template-columns:172px 1fr;gap:8px;align-items:end;min-height:262px;
  background:linear-gradient(#2a1418,#160b0e);border:3px solid #6b3a22;box-shadow:inset 0 0 0 2px #000,0 4px 0 #000;padding:10px 10px 0}
.ps-palco::after{content:"";position:absolute;left:10px;right:10px;bottom:0;height:14px;background:#0d0709;opacity:.6}
.ps-corpo{width:150px;height:250px;justify-self:center;background-repeat:no-repeat;background-position:0 100%;image-rendering:pixelated;position:relative;z-index:1;align-self:end}
.ps-info{align-self:center;padding-bottom:20px;color:#f1d9a8}
.ps-nome{font-size:28px;line-height:1;color:#fff2c8;text-shadow:0 2px 0 #000}
.ps-poder{margin-top:8px;font-size:20px;color:#e3b341}
.ps-desc{margin-top:4px;font-size:17px;line-height:1.15;color:#e8d6b0}
.ps-tranca{margin-top:8px;font-size:16px;color:#ff8a7a}
.ps-fila{display:grid;grid-template-columns:repeat(5,1fr);gap:6px}
.ps-card{position:relative;aspect-ratio:1/1;padding:0;border:3px solid #4a2a1a;background:#24130f;box-shadow:inset 0 0 0 2px #000,0 3px 0 #000;
  background-repeat:no-repeat;background-position:0 100%;image-rendering:pixelated;cursor:pointer;overflow:hidden}
.ps-card.sel{border-color:#e3b341;background-color:#3a2014;box-shadow:inset 0 0 0 2px #000,0 0 0 2px #e3b341,0 3px 0 #000}
.ps-card.trava{filter:brightness(0) drop-shadow(0 0 0 #000);background-color:#24130f}
.ps-card.trava::after{content:"";position:absolute;inset:0}
.ps-cad{position:absolute;right:2px;top:2px;width:14px;height:14px;z-index:2;pointer-events:none;
  background:linear-gradient(#cfc8b2,#cfc8b2) 3px 6px/8px 7px no-repeat,radial-gradient(circle at 7px 6px,transparent 2.5px,#cfc8b2 2.6px,#cfc8b2 4px,transparent 4.1px) 0 0/14px 8px no-repeat}
.ps-fwrap{position:relative}
.ps-bts{display:flex;gap:8px}
.ps-bts .rolar{flex:1;font-size:26px!important}
.ps-bts .rolar[disabled]{opacity:.45;filter:grayscale(1)}
@keyframes ps-pula{0%{transform:translateY(0)}35%{transform:translateY(-10px)}70%{transform:translateY(0)}85%{transform:translateY(-3px)}100%{transform:translateY(0)}}
.ps-corpo.pula{animation:ps-pula .55s ease-out}
.slot[data-ling]{font-size:12px!important;letter-spacing:-.5px}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]

r1('<div class="inicio" id="painel" hidden><div class="col" id="painel-col"></div></div>',
   '<div class="inicio" id="painel" hidden><div class="col" id="painel-col"></div></div>\n'
   '<div class="inicio" id="perso" hidden><div class="col">'
   '<h2 class="ps-tit px">ESCOLHA SEU PERSONAGEM</h2>'
   '<div class="ps-palco"><div class="ps-corpo" id="ps-corpo"></div><div class="ps-info"><div class="ps-nome px" id="ps-nome"></div>'
   '<div class="ps-poder px" id="ps-poder"></div><div class="ps-desc" id="ps-desc"></div><div class="ps-tranca px" id="ps-tranca"></div></div></div>'
   '<div class="ps-fila" id="ps-fila"></div>'
   '<div class="ps-bts"><button class="rolar px opc" id="ps-voltar" type="button">VOLTAR</button><button class="rolar px" id="ps-ok" type="button">COMEÇAR</button></div>'
   '</div></div>')

ARTE = 'var PERSO_ARTE=' + json.dumps(A) + ';\n'
JS = ARTE + r'''
// Personagens jogáveis: cada um com uma vantagem fixa na noitada. Os bloqueados abrem por conquista (guardada no aparelho).
var PERSOS=[
  {id:"capivara",nome:"Capivara",poder:"Tranquilona",desc:"Nos duelos, a garrafa aguenta 10 pontos a mais de diferença antes de estourar."},
  {id:"tamandua",nome:"Tamanduá",poder:"Língua comprida",desc:"Uma vez por fase de meta, rola de novo um dado sem gastar lance (botão Língua)."},
  {id:"arara",nome:"Arara-azul",poder:"Olho vivo",desc:"A caça-níquel mostra sempre uma opção a mais para escolher."},
  {id:"lobo",nome:"Lobo-guará",poder:"Notívago",desc:"Nas fases com maldição, o desconto na meta é o dobro.",trava:"Vença o duelo da fase 10 para liberar."},
  {id:"onca",nome:"Onça-pintada",poder:"Rainha da noite",desc:"Começa a noitada com uma bênção rara.",trava:"Vença uma noitada para liberar."}];
function persoPor(id){for(var i=0;i<PERSOS.length;i++)if(PERSOS[i].id===id)return PERSOS[i];return null}
function persoLib(){var o={};try{o=JSON.parse(localStorage.getItem("matraq-perso-v1"))||{}}catch(e){}if(typeof TESTE!=="undefined"&&TESTE){o.lobo=1;o.onca=1}return o}
function persoLiberado(id){var p=persoPor(id);return p&&(!p.trava||!!persoLib()[id])}
function persoLibera(id){   // devolve true se acabou de liberar
  var o={};try{o=JSON.parse(localStorage.getItem("matraq-perso-v1"))||{}}catch(e){}
  if(o[id])return false;o[id]=1;try{localStorage.setItem("matraq-perso-v1",JSON.stringify(o))}catch(e){}return true;
}
function temPerso(id){return !!(R&&R.perso===id)}
var PS={sel:null,cb:null,pisca:0,quadro:0};
function psFundo(el,a,q,n,alt){   // quadro q de uma tira de n quadros, escalada para a altura alt
  var k=alt/a.h;el.style.backgroundImage="url("+a.src+")";el.style.backgroundSize=(a.w*n*k)+"px "+alt+"px";
  el.style.backgroundPosition=(-q*a.w*k)+"px 100%";return a.w*k;
}
function escolhePerso(cb){
  PS.cb=cb;var ult=null;try{ult=localStorage.getItem("matraq-perso-ult")}catch(e){}
  PS.sel=ult&&persoLiberado(ult)?ult:"capivara";PS.quadro=0;
  $("ps-fila").innerHTML=PERSOS.map(function(p){var lib=persoLiberado(p.id);
    return '<span class="ps-fwrap"><button type="button" class="ps-card'+(lib?'':' trava')+'" data-p="'+p.id+'" aria-label="'+(lib?p.nome:"Bloqueado")+'" style="width:100%"></button>'+(lib?'':'<i class="ps-cad"></i>')+'</span>'}).join("");
  $("perso").hidden=false;psFila().forEach(function(b){b.style.width="100%"});psDesenha();psPiscaLoop();
}
function psFila(){return Array.prototype.slice.call($("ps-fila").querySelectorAll(".ps-card"))}
function psDesenha(){
  var p=persoPor(PS.sel),lib=persoLiberado(PS.sel),a=PERSO_ARTE[PS.sel];
  var w=psFundo($("ps-corpo"),a.c,PS.quadro,2,250);$("ps-corpo").style.width=Math.round(w)+"px";
  $("ps-corpo").style.filter=lib?"":"brightness(0)";
  $("ps-nome").textContent=lib?p.nome:"???";$("ps-poder").textContent=lib?p.poder:"Bloqueado";
  $("ps-desc").textContent=lib?p.desc:"";$("ps-tranca").textContent=lib?"":p.trava;
  $("ps-ok").disabled=!lib;
  psFila().forEach(function(b){
    var id=b.getAttribute("data-p"),bb=PERSO_ARTE[id].b,lado=b.clientWidth||64;b.classList.toggle("sel",id===PS.sel);
    psFundo(b,bb,id===PS.sel&&PS.pisca?1:0,4,lado*bb.h/bb.w*1.05);
  });
}
function psPiscaLoop(){   // o escolhido pisca de vez em quando
  if($("perso").hidden)return;
  PS.pisca=1;psDesenha();setTimeout(function(){PS.pisca=0;if(!$("perso").hidden)psDesenha()},140);
  setTimeout(psPiscaLoop,2200+Math.random()*2500);
}
$("ps-fila").addEventListener("click",function(e){
  var b=e.target.closest("[data-p]");if(!b)return;PS.sel=b.getAttribute("data-p");PS.quadro=0;
  if(persoLiberado(PS.sel)){somFica(true);var c=$("ps-corpo");c.classList.remove("pula");void c.offsetWidth;c.classList.add("pula")}else somAnota(0);
  psDesenha();
});
$("ps-voltar").addEventListener("click",function(){$("perso").hidden=true;abrirInicio(false)});
$("ps-ok").addEventListener("click",function(){
  if(!persoLiberado(PS.sel)||PS.indo)return;PS.indo=1;
  try{localStorage.setItem("matraq-perso-ult",PS.sel)}catch(e){}
  PS.quadro=1;psDesenha();var c=$("ps-corpo");c.classList.remove("pula");void c.offsetWidth;c.classList.add("pula");somAnota(1);
  var o=centro(c);particulas(o.x,o.y-40,30,["#e3b341","#fff6dc"],{v:260});
  setTimeout(function(){PS.indo=0;$("perso").hidden=true;var cb=PS.cb;PS.cb=null;if(cb)cb(PS.sel)},750);
});
window.addEventListener("resize",function(){if(!$("perso").hidden)psDesenha()});
'''
r1('$("ini-cont").addEventListener("click",continuar);', '$("ini-cont").addEventListener("click",continuar);\n' + JS)

# nova noitada passa pela escolha
r1('''function novaRun(){
  R={v:3,fase:1,''', '''function novaRun(){cancelaCena();fecharInicio();$("painel").hidden=true;escolhePerso(novaRunCom)}
function novaRunCom(perso){
  R={v:3,perso:perso||"capivara",fase:1,''')
r1('''  recalcMods();comecaFase(true);
}''', '''  if(R.perso==="onca"){var raras=BONUS.filter(function(b){return b.t==="rel"&&b.r==="r"});R.relics.push(raras[Math.floor(Math.random()*raras.length)].id)}   // onça: começa com uma bênção rara
  recalcMods();comecaFase(true);
}''')
# teste: mantém o personagem
r1('var rel=R?R.relics:[],it=R?R.itens:[];', 'var rel=R?R.relics:[],it=R?R.itens:[],pr=R&&R.perso||"capivara";')
r1('''R={v:3,fase:f,k:0,relics:rel,''', '''R={v:3,perso:pr,fase:f,k:0,relics:rel,''')

# primeira fase: lembra o personagem e a vantagem
r1('''  var m=R.mald&&MALD[R.mald];
  if(m){''', '''  var m=R.mald&&MALD[R.mald],pp=persoPor(R.perso);
  if(R.fase===1&&pp)l.push('<b>'+pp.nome+'</b>, '+pp.poder.toLowerCase()+': '+pp.desc);
  if(m){''')

# capivara: limite da bomba +10
r1('function limitesDuelo(D){var out=[],i;for(i=0;i<D.rod;i++)out.push(Math.round((D.l0-(D.l0-25)*i/(D.rod-1))/5)*5);return out}',
   'function limitesDuelo(D){var out=[],i,x=temPerso("capivara")?10:0;for(i=0;i<D.rod;i++)out.push(Math.round((D.l0-(D.l0-25)*i/(D.rod-1))/5)*5+x);return out}   // capivara: +10')
# lobo-guará: desconto de maldição em dobro
r1('m-=COMP*custoMald()*f*(espBloco(R.k)-espBloco(kAnt()));', 'm-=COMP*custoMald()*(temPerso("lobo")?2:1)*f*(espBloco(R.k)-espBloco(kAnt()));   // lobo-guará: dobro')
# arara: uma opção a mais na caça-níquel
r1('var cx=-1;if(R.mald){cx=esc.length;esc.push(pegaBonus(sorteiaRar(w),esc))}',
   'var cx=-1;if(R.mald){cx=esc.length;esc.push(pegaBonus(sorteiaRar(w),esc))}\n    if(temPerso("arara"))esc.push(pegaBonus(sorteiaRar(w),esc));   // arara: olho vivo')

# tamanduá: língua (rola de novo um dado, uma vez por fase de meta)
r1("  if(M&&M.rolext)h+='<button type=\"button\" class=\"slot px rext'+(R.rext?' vazio':'')+'\" data-rext=\"1\" aria-label=\"Rolamento extra da fase\">+1/F</button>';",
   "  if(M&&M.rolext)h+='<button type=\"button\" class=\"slot px rext'+(R.rext?' vazio':'')+'\" data-rext=\"1\" aria-label=\"Rolamento extra da fase\">+1/F</button>';\n"
   "  if(temPerso(\"tamandua\"))h+='<button type=\"button\" class=\"slot px rext'+(R.lingua?' vazio':'')+(modoLing?' ativo':'')+'\" data-ling=\"1\" aria-label=\"Língua comprida\">Língua</button>';")
r1('var b=e.target.closest("[data-it],[data-rext]");if(!b)return;\n  if(b.hasAttribute("data-rext"))usaRext();',
   'var b=e.target.closest("[data-it],[data-rext],[data-ling]");if(!b)return;\n  if(b.hasAttribute("data-ling"))usaLingua();else if(b.hasAttribute("data-rext"))usaRext();')
r1('function usaRext(){', '''var modoLing=false;
function usaLingua(){
  if(!R||S.fim||rolando)return;
  if(modoLing){modoLing=false;desenha();return}
  if(R.lingua){abrePainel("Língua comprida",["Já usada nesta fase. Volta na próxima."],[{txt:"OK"}]);return}
  if(S.jogadas===0){abrePainel("Língua comprida",["Role os dados antes de usar a língua."],[{txt:"OK"}]);return}
  modoItem=-1;modoLing=true;desenha();
}
function linguaDado(i){
  modoLing=false;R.lingua=true;var antes=S.dados.slice(),v=sorteia();
  if(window.TESTE_PROX){v=TESTE_PROX[i];window.TESTE_PROX=null}
  S.dados[i]=v;S.boca=false;S.guardado[i]=false;somFica(true);desenha();salvaRun();
  var cd=centro($("dados").children[i]);particulas(cd.x,cd.y,18,["#c98a5a","#f1d9a8","#fff6dc"],{v:260});tremer(1);
  checa666(antes);
}
function usaRext(){''')
r1('if(modoItem>=0&&R&&!rolando){escolheDado(+b.getAttribute("data-i"));return}',
   'if(modoLing&&R&&!rolando){linguaDado(+b.getAttribute("data-i"));return}if(modoItem>=0&&R&&!rolando){escolheDado(+b.getAttribute("data-i"));return}')
r1('$("dica-t").textContent=modoItem>=0?', '$("dica-t").textContent=modoLing?"Língua comprida: toque no dado que quer rolar de novo.":modoItem>=0?')
# a língua recarrega a cada fase
r1('R.rext=false;R.cedo=false;', 'R.rext=false;R.lingua=false;modoLing=false;R.cedo=false;')

# conquistas: lobo-guará (duelo da fase 10) e onça (noitada vencida)
r1('''  R.duelo={res:res};R.hist.push({f:R.fase,pts:res.eu,alvo:res.ele,duelo:1});salvaRun();''',
   '''  R.duelo={res:res};R.hist.push({f:R.fase,pts:res.eu,alvo:res.ele,duelo:1});salvaRun();
  if(res.vence&&R.fase===10&&persoLibera("lobo"))setTimeout(function(){faixa("NOVO PERSONAGEM","Lobo-guará liberado","o");somFim()},400);''')
r1('''  var du=R.duelo&&R.duelo.res,D=DUELOS[R.fase];
  abrePainel(venceu?"Noitada completa!":"Noitada encerrada",[''', '''  var du=R.duelo&&R.duelo.res,D=DUELOS[R.fase],novaOnca=venceu&&persoLibera("onca");
  abrePainel(venceu?"Noitada completa!":"Noitada encerrada",[
    novaOnca?'<b style="color:#e3b341">Novo personagem liberado: Onça-pintada!</b>':"",''')
r1('''    "Bônus: "+listaBonus()+"."],''', '''    "Bônus: "+listaBonus()+"."].filter(Boolean),''')
# painel de bônus mostra o personagem
r1('''  if(!l.length)l=["Nenhum bônus ainda. A caça-níquel oferece três a cada fase vencida e você escolhe um."];''',
   '''  if(!l.length)l=["Nenhum bônus ainda. A caça-níquel oferece três a cada fase vencida e você escolhe um."];
  var pp=persoPor(R.perso);if(pp)l.unshift('<b>'+pp.nome+'</b> · '+pp.poder+': '+pp.desc);''')
open(p, 'w', encoding='utf-8').write(s); print('ok')
