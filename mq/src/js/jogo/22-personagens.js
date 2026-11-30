

// mão em pixel art (punho fechado + braço de manga azul). d = quanto ela está afastada, na diagonal do braço.

var PATAS_ARTE={"capivara": [{"src": "assets/patas/capivara_fechada.png?f9521e95", "w": 197, "h": 68}, {"src": "assets/patas/capivara_aberta.png?1dc0ac62", "w": 211, "h": 75}], "tamandua": [{"src": "assets/patas/tamandua_fechada.png?3152cc6b", "w": 189, "h": 68}, {"src": "assets/patas/tamandua_aberta.png?55968ed4", "w": 201, "h": 74}], "arara": [{"src": "assets/patas/arara_fechada.png?2d3c7a11", "w": 177, "h": 68}, {"src": "assets/patas/arara_aberta.png?d1f6a055", "w": 191, "h": 72}], "lobo": [{"src": "assets/patas/lobo_fechada.png?372a344a", "w": 175, "h": 68}, {"src": "assets/patas/lobo_aberta.png?9bc39bb8", "w": 188, "h": 73}], "onca": [{"src": "assets/patas/onca_fechada.png?c378cc48", "w": 175, "h": 68}, {"src": "assets/patas/onca_aberta.png?b06556a9", "w": 190, "h": 73}], "purim": [{"src": "assets/patas/purim_fechada.png?4c659b36", "w": 159, "h": 68}, {"src": "assets/patas/purim_aberta.png?5835b592", "w": 166, "h": 81}]},PATAS_IMG={};
function pintaPataPerso(c,d,aberta){
  var id=(typeof R!=="undefined"&&R&&R.perso)||(function(){try{return localStorage.getItem("matraq-perso-ult")}catch(e){return null}})()||"purim";
  var q=PATAS_IMG[id]||PATAS_IMG.capivara,a=PATAS_ARTE[id]||PATAS_ARTE.capivara,k=aberta?1:0,im=q[k],m=a[k];
  if(!im||!im.complete||!im.naturalWidth)return false;
  var w=m.w/4,h=m.h/4,fx=w-h*.55,fy=h*.5;     // centro do punho dentro do sprite
  c.save();c.imageSmoothingEnabled=false;c.translate(39-d,40+d);c.rotate(-.72);c.drawImage(im,-fx,-fy,w,h);c.restore();
  return true}
function psPerfil(){var d=lerSave();$("ps-nomej").value=d.nome;$("ps-fichas").innerHTML=fichasTxt(d.fichas)}

var PERSO_ARTE={"tamandua": {"b": {"src": "assets/personagens/tamandua_busto.png?af00c991", "w": 72, "h": 66}, "c": {"src": "assets/personagens/tamandua_corpo.png?6efc3df1", "w": 82, "h": 124}}, "onca": {"b": {"src": "assets/personagens/onca_busto.png?47d52c58", "w": 72, "h": 72}, "c": {"src": "assets/personagens/onca_corpo.png?bce89dcc", "w": 64, "h": 124}}, "lobo": {"b": {"src": "assets/personagens/lobo_busto.png?d638128e", "w": 72, "h": 76}, "c": {"src": "assets/personagens/lobo_corpo.png?224b63d8", "w": 63, "h": 125}}, "arara": {"b": {"src": "assets/personagens/arara_busto.png?2994e255", "w": 72, "h": 68}, "c": {"src": "assets/personagens/arara_corpo.png?c57e2ad9", "w": 85, "h": 124}}, "capivara": {"b": {"src": "assets/personagens/capivara_busto.png?5df58329", "w": 72, "h": 61}, "c": {"src": "assets/personagens/capivara_corpo.png?b7bee469", "w": 71, "h": 125}}, "purim": {"b": {"src": "assets/personagens/purim_busto.png?fccbd40b", "w": 72, "h": 72}, "c": {"src": "assets/personagens/purim_corpo.png?8c1c8a12", "w": 74, "h": 125}}};

// Personagens jogáveis: cada um com uma vantagem fixa na noitada. Os bloqueados abrem por conquista (guardada no aparelho).
var PERSOS=[
  {id:"purim",nome:"Purim",poder:"Faro de rua",desc:"Nas mesas, prata e ouro ficam 25% mais perto da meta."},
  {id:"capivara",nome:"Capivara",poder:"Tranquilona",desc:"Nos duelos, a garrafa aguenta 10 pontos a mais de diferença antes de estourar.",trava:"Vença a Noitada com o Purim para liberar."},
  {id:"tamandua",nome:"Tamanduá",poder:"Língua comprida",desc:"Uma vez por mesa, rola de novo um dado sem gastar lance (botão Língua).",trava:"Vença a Noitada com o Purim para liberar."},
  {id:"arara",nome:"Arara-azul",poder:"Olho vivo",desc:"A caça-níquel mostra sempre uma opção a mais para escolher.",trava:"Vença a Noitada com o Purim para liberar."},
  {id:"lobo",nome:"Lobo-guará",poder:"Notívago",desc:"Nas mesas com maldição, o desconto na meta é o dobro.",trava:"Vença a Noitada com o Purim para liberar."},
  {id:"onca",nome:"Onça-pintada",poder:"Rainha da noite",desc:"Começa a noitada com uma bênção rara.",trava:"Vença a Noitada com o Purim para liberar."}];
function persoPor(id){for(var i=0;i<PERSOS.length;i++)if(PERSOS[i].id===id)return PERSOS[i];return null}
function persoLib(){var o={};try{o=JSON.parse(localStorage.getItem("matraq-perso-v1"))||{}}catch(e){}if(typeof TESTE!=="undefined"&&TESTE){o.capivara=o.tamandua=o.arara=o.lobo=o.onca=1}return o}
function persoLiberado(id){var p=persoPor(id);return p&&(!p.trava||!!persoLib()[id])}
function persoLibera(id){   // devolve true se acabou de liberar
  var o={};try{o=JSON.parse(localStorage.getItem("matraq-perso-v1"))||{}}catch(e){}
  if(o[id])return false;o[id]=1;try{localStorage.setItem("matraq-perso-v1",JSON.stringify(o))}catch(e){}return true;
}
function semFimLiberado(){try{if(localStorage.getItem("matraq-semfim-v1"))return true}catch(e){}var o=persoLib();return ["capivara","tamandua","arara","lobo","onca"].every(function(k){return o[k]})}
function liberaTudo(){   // vencer a Noitada libera a Noitada sem fim e todos os personagens
  try{localStorage.setItem("matraq-semfim-v1","1")}catch(e){}
  return PERSOS.filter(function(p){return p.trava&&persoLibera(p.id)}).map(function(p){return p.nome})}
function liberaMeta(id,nome){if(persoLibera(id))setTimeout(function(){faixa("NOVO PERSONAGEM",nome+" liberado","o");somFim()},900)}
function temPerso(id){return !!(R&&R.perso===id)}
var PS={sel:null,cb:null,pisca:0,quadro:0};
function psFundo(el,a,q,n,alt){   // quadro q de uma tira de n quadros, escalada para a altura alt
  var k=alt/a.h;el.style.backgroundImage="url("+a.src+")";el.style.backgroundSize=(a.w*n*k)+"px "+alt+"px";
  el.style.backgroundPosition=(-q*a.w*k)+"px 100%";return a.w*k;
}
function escolhePerso(cb){
  PS.cb=cb;var ult=null;try{ult=localStorage.getItem("matraq-perso-ult")}catch(e){}
  PS.sel=ult&&persoLiberado(ult)?ult:"purim";PS.quadro=0;
  $("ps-fila").innerHTML=PERSOS.map(function(p){var lib=persoLiberado(p.id);
    return '<span class="ps-fwrap"><button type="button" class="ps-card'+(lib?'':' trava')+'" data-p="'+p.id+'" aria-label="'+(lib?p.nome:"Bloqueado")+'" style="width:100%"></button>'+(lib?'':'<i class="ps-cad"></i>')+'</span>'}).join("");
  psPerfil();$("perso").hidden=false;psFila().forEach(function(b){b.style.width="100%"});psDesenha();psPiscaLoop();
}
function psFila(){return Array.prototype.slice.call($("ps-fila").querySelectorAll(".ps-card"))}
function psDesenha(){
  var p=persoPor(PS.sel),lib=persoLiberado(PS.sel),a=PERSO_ARTE[PS.sel];
  var w=psFundo($("ps-corpo"),a.c,PS.quadro,2,250);$("ps-corpo").style.width=Math.round(w)+"px";
  $("ps-corpo").style.filter=lib?"":"brightness(0)";
  $("ps-nome").textContent=lib?p.nome:"???";$("perso").classList.toggle("protag",PS.sel==="purim");$("ps-poder").textContent=lib?p.poder:"Bloqueado";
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
  try{localStorage.setItem("matraq-perso-ult",PS.sel)}catch(e){}var dsv=lerSave();dsv.nome=$("ps-nomej").value.trim().slice(0,14);gravaSave(dsv);
  PS.quadro=1;psDesenha();var c=$("ps-corpo");c.classList.remove("pula");void c.offsetWidth;c.classList.add("pula");somAnota(1);
  var o=centro(c);particulas(o.x,o.y-40,30,["#e3b341","#fff6dc"],{v:260});
  setTimeout(function(){PS.indo=0;$("perso").hidden=true;var cb=PS.cb;PS.cb=null;if(cb)cb(PS.sel)},750);
});
