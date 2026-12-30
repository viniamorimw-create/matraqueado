/*[online]*/ /* ---------- duelo online da mesa (KAT4 pixel): vários jogadores de verdade, 10 rodadas, a garrafa estoura em quem ficar para trás ----------
   Cada celular roda o mesmo duelo e recebe as jogadas dos outros na mesma ordem, então todos chegam ao mesmo resultado.
   J.eu é sempre você; J.ele é quem está na câmera: o jogador da vez ou, quando você troca a cartela, quem você está espiando. */
var ONL=null;
/* Purim como adversário (cara 5): expressões, chegada andando e queda quando a garrafa estoura */
sprCarrega(5,"../../assets/rivais/expressoes_purim.png?__BUILD__",56,60);
chegaCarrega(5,"../../assets/rivais/chegada_purim.png?__BUILD__",{"aw": 67, "ah": 96, "senta": [[0, 96, 56, 86, 69, -34], [56, 96, 56, 86, 69, -34], [112, 96, 56, 86, 69, -28]]});
QUEDA[5]={w:78,h:82,fr:[1,2,3,4,5,6,7,8].map(function(n){return "../../assets/rivais/queda_purim/0"+n+".png?__BUILD__"})};
QUEDA[5].img=QUEDA[5].fr.map(function(x){var i=new Image();i.src=x;return i});

function onlEsc(t){return String(t).replace(/[<>&"]/g,"")}
function onlAtivos(){var r=[];ONL.P.forEach(function(p,i){if(!p.fora)r.push(i)});return r}
function onlProxOutro(i,soAtivos){var n=ONL.P.length,k,j;for(k=1;k<=n;k++){j=(i+k)%n;if(j!==ONL.eu&&(!soAtivos||!ONL.P[j].fora))return j}return -1}
function onlFoco(i){
  if(!ONL)return;
  if(i<0||i===ONL.eu){J.ele=ONL.vazio;CFG.look=ONL.vazio.look;CFG.nome="—";CFG.curto="—";return}
  var mudou=ONL.foco!==i;ONL.foco=i;var P=ONL.P[i];J.ele=P;CFG.look=P.look;CFG.nome=P.nome;CFG.curto=P.nome.length>9?P.nome.slice(0,9):P.nome;
  if(mudou){CENA.chega=null;CENA.olha=0}
}
function onlDif(){   // pressão: quanto você está atrás de quem lidera (se você lidera, quanto o último está atrás)
  var at=onlAtivos();if(!at.length)return 0;
  var tots=at.map(function(i){return ONL.P[i].tot}),top=Math.max.apply(null,tots),eu=ONL.P[ONL.eu];
  if(!eu.fora&&eu.tot<top)return top-eu.tot;
  var outros=at.filter(function(i){return i!==ONL.eu}).map(function(i){return ONL.P[i].tot});
  return outros.length?top-Math.min.apply(null,outros):0;
}
function abrirOnline(cfg){
  CFG={look:0,nome:"Rival",curto:"",pensa:1,forca:0,erro:0,podTxt:"",pontosEu:null,aoFim:cfg.aoFim||null,aoSair:cfg.aoSair||null,ext:null};
  RODADAS=10;LIMITES=[60,56,52,48,44,40,36,32,28,25];
  try{$("tag-fase").textContent="MESA"}catch(e){}
  ONL={P:cfg.nomes.map(function(n,i){return {nome:onlEsc(n),look:cfg.looks[i],sc:{},tot:0,fora:false}}),eu:cfg.eu,vez:-1,foco:-1,fila:{},filaB:{},ctl:{},fora:{},host:false,botT:0,env:cfg.env||function(){},ocup:false,
       vazio:{nome:"—",look:cfg.looks[(cfg.eu+1)%cfg.looks.length]||0,sc:{},tot:0,fora:true}};
  host.hidden=false;try{X1.prepara()}catch(e){}tema();
  ficha++;
  J={rod:0,vez:"ele",eu:ONL.P[cfg.eu],ele:ONL.vazio,dados:[0,0,0,0,0],guard:[false,false,false,false,false],lances:0,boca:false,fim:null,nova:null,extra:0,carta:null,modo:-1,primeiro:"eu"};
  vendo="eu";ocupado=true;
  CENA.alvo=Math.PI;CENA.ang=Math.PI;CENA.vel=0;CENA.boom=null;CENA.morto=null;CENA.dadosDele=null;CENA.balao=null;INTRO=null;
  $("tela").hidden=true;$("tela").classList.remove("quem");
  onlFoco(ONL.P.length>1?(cfg.eu===0?onlProxOutro(0,true):0):-1);
  CENA.chega=CHG[CFG.look]?{t0:CENA.t}:null;   // o primeiro adversário chega andando e senta
  if(!rodando){rodando=true;CENA.ult=0;requestAnimationFrame(desenhaCena)}
  desenha();
  var f=ficha;setTimeout(function(){if(f===ficha)onlVez(0)},CENA.chega?3300:300);
}
function onlVez(i){
  if(!ONL||J.fim)return;
  ONL.vez=i;J.lances=0;J.dados=[0,0,0,0,0];J.guard=[false,false,false,false,false];J.boca=false;J.nova=null;J.modo=-1;J.extra=0;
  onlMarcas(i);
  if(i===ONL.eu&&ONL.ctl[i]!=="b"){J.vez="eu";vendo="eu";ocupado=false;if(J.ele===ONL.vazio||J.ele.fora)onlFoco(onlProxOutro(ONL.eu,true));aviso("SUA VEZ","p")}
  else if(i===ONL.eu){J.vez="ele";vendo="eu";ocupado=true;if(J.ele===ONL.vazio||J.ele.fora)onlFoco(onlProxOutro(ONL.eu,true));aviso("O BOT JOGA POR VOCÊ","p")}
  else{J.vez="ele";onlFoco(i);vendo="ele";ocupado=true;aviso("VEZ DE "+ONL.P[i].nome.toUpperCase()+(ONL.ctl[i]==="b"?" (BOT)":""),"p")}
  giraBomba();desenha();onlProcessa();onlBotPasso();
}
async function onlProcessa(){
  if(!ONL||ONL.ocup||J.fim)return;
  if(ONL.vez!==ONL.eu&&ONL.P[ONL.vez]&&ONL.P[ONL.vez].fora){onlFimVez();return}   // quem estava na vez saiu
  if(ONL.vez===ONL.eu&&ONL.ctl[ONL.eu]!=="b"){onlMarcas(ONL.eu);if(ONL.ctl[ONL.eu]!=="b")return;J.vez="ele";ocupado=true;desenha()}
  var a=onlProx(ONL.vez);if(!a)return;(ONL.log=ONL.log||[]).length>300&&ONL.log.splice(0,100);ONL.log.push('ap '+ONL.vez+' '+a.t+(a.c!=null?a.c:'')+' r'+J.rod+' l'+J.lances+(a.q!=null?' bot':''));
  var pressa=(ONL.fila[ONL.vez]||[]).length+(ONL.filaB[ONL.vez]||[]).length>2;   // voltando de uma saída: alcança os outros sem animação longa
  ONL.ocup=true;var f=ficha,i,k;
  try{
    if(a.t==="r"){
      if(a.g)J.guard=a.g.slice();
      var todos=J.lances===0||J.guard.every(function(g){return !g});somRola();
      if(!pressa)for(k=0;k<5;k++){for(i=0;i<5;i++)if(!J.guard[i])J.dados[i]=sorteia();desenha(true);await espera(rapido()?60:90);if(f!==ficha)return}
      J.dados=a.d.slice();J.boca=todos;J.lances++;desenha();if(!pressa)falaJogada(J.dados,J.boca);
      await espera(pressa?30:250);if(f!==ficha)return;
    }else if(a.t==="g"){J.guard=a.g.slice();somTique();desenha()}
    else if(a.t==="a"&&CATS[a.c]){
      var cam=J.ele;J.ele=ONL.P[ONL.vez];var p=anota("ele",a.c);J.ele=cam;   // anota na cartela de quem está na vez, mesmo se você estiver espiando outro
      aviso(ONL.P[ONL.vez].nome+": "+(p?"+"+p+" ":"riscou ")+CATS[a.c].nome,"p");desenha();
      await espera(pressa?60:rapido()?700:1000);if(f!==ficha)return;
      ONL.ocup=false;onlFimVez();return;
    }
  }finally{if(f===ficha&&ONL)ONL.ocup=false}
  onlProcessa();onlBotPasso();
}
function onlFimVez(){
  if(!ONL||J.fim)return;
  J.dados=[0,0,0,0,0];J.guard=[false,false,false,false,false];J.lances=0;
  for(var j=ONL.vez+1;j<ONL.P.length;j++)if(!ONL.P[j].fora){onlVez(j);return}   // ainda falta alguém nesta rodada
  onlConfere();
}
function explodeVis(quem){
  var p=posBomba();CENA.boom={x:p.x,y:p.y,t0:performance.now()};CENA.morto=quem;
  somBoom();treme("treme");if(efeitosOk()){var fl=$("flash");fl.classList.remove("on");void fl.offsetWidth;fl.classList.add("on")}
}
async function onlEstoura(i){
  var f=ficha,p=ONL.P[i];p.fora=true;
  if(i===ONL.eu){vendo="eu";desenha();explodeVis("eu");aviso("ESTOUROU EM VOCÊ!","")}
  else{onlFoco(i);vendo="ele";desenha();await espera(400);if(f!==ficha)return;explodeVis("ele");aviso("ESTOUROU EM "+p.nome.toUpperCase()+"!","")}
  await espera(i!==ONL.eu&&QUEDA[p.look]?3900:1900);if(f!==ficha)return;
  CENA.boom=null;CENA.morto=null;
  if(i!==ONL.eu)onlFoco(onlProxOutro(ONL.eu,true));
  desenha();
}
async function onlConfere(){
  var f=ficha,L=limite(),at=onlAtivos();
  var top=Math.max.apply(null,at.map(function(i){return ONL.P[i].tot}));
  var cai=ONL.P.length>1?at.filter(function(i){return top-ONL.P[i].tot>L}):[];
  J.rod++;
  if(J.rod>=RODADAS&&ONL.P.length>1){   // último tapa: a garrafa estoura em quem terminou atrás
    var vivos=at.filter(function(i){return cai.indexOf(i)<0});
    if(vivos.length>1){var mn=Math.min.apply(null,vivos.map(function(i){return ONL.P[i].tot}));if(mn<top)vivos.forEach(function(i){if(ONL.P[i].tot===mn)cai.push(i)})}
    J.ultimo=true;await espera(500);if(f!==ficha)return;
    somTapa();treme("tapa");aviso("ÚLTIMO TAPA!","p");await espera(1100);if(f!==ficha)return;
  }else if(cai.length){giraBomba();await espera(700);if(f!==ficha)return}
  for(var k=0;k<cai.length;k++){await onlEstoura(cai[k]);if(f!==ficha)return}
  var resta=onlAtivos();
  if(J.rod>=RODADAS||(ONL.P.length>1&&resta.length<=1)){onlFim();return}
  onlVez(resta[0]);
}
function onlFim(){
  if(!ONL||J.fim)return;
  var at=onlAtivos(),ord=ONL.P.map(function(p,i){return i}).sort(function(a,b){return ONL.P[b].tot-ONL.P[a].tot});
  var venc=at.length?at.reduce(function(a,b){return ONL.P[b].tot>ONL.P[a].tot?b:a}):ord[0],eu=ONL.P[ONL.eu],ganhei=venc===ONL.eu;
  J.fim=ganhei?"eu":"ele";ocupado=true;vendo="eu";if(!ganhei)onlFoco(venc);desenha();
  var h='<h2'+(ganhei?' class="bom"':'')+'>'+(ganhei?"VOCÊ VENCEU":ONL.P[venc].nome.toUpperCase()+" VENCEU")+'</h2>'+
    '<p>'+(J.ultimo?"Último tapa: as rodadas acabaram e a garrafa estourou em quem terminou atrás.":"A garrafa estourou em quem ficou para trás.")+'</p>'+
    '<p class="placar" style="font-size:22px;line-height:1.25">'+ord.map(function(i,k){var p=ONL.P[i];return (k+1)+". "+(i===ONL.eu?"VOCÊ":p.nome.toUpperCase())+" "+p.tot+(p.fora&&i!==venc?" ✖":"")}).join("<br>")+'</p>'+
    '<p>Rodada '+Math.min(J.rod,RODADAS)+' de '+RODADAS+'.</p><button type="button" id="de-novo">CONTINUAR</button>';
  $("cx").innerHTML=h;$("tela").classList.remove("quem");$("tela").hidden=false;
  var feito=false,cb=CFG.aoFim,res={pts:eu.tot,vence:ganhei};
  function sai(){if(feito)return;feito=true;fechar();if(cb)cb(res)}
  $("de-novo").onclick=sai;setTimeout(sai,9000);
  ONL.env({t:"fim",pts:eu.tot});
}
function onlPula(i){   // quem saiu da mesa: fica fora (cartela fechada) e a vez passa
  if(!ONL||!ONL.P[i]||ONL.P[i].fora||J.fim)return;
  ONL.P[i].fora=true;ONL.fila[i]=[];aviso(ONL.P[i].nome+" saiu","p");
  if(ONL.foco===i&&ONL.vez!==i)onlFoco(onlProxOutro(ONL.eu,true));
  if(ONL.vez===i){if(!ONL.ocup)onlFimVez();return}
  if(ONL.P.length>1&&onlAtivos().length<=1){onlFim();return}
  desenha();
}
function onlPlaca(v){   // tocar na placa do adversário passa a câmera e a cartela para o próximo jogador
  if(v==="ele"){if(vendo==="ele"&&ONL.P.length>2)onlFoco(onlProxOutro(ONL.foco<0?ONL.eu:ONL.foco,false));vendo=J.ele===ONL.vazio?"eu":"ele"}
  else vendo="eu";
  desenhaPlacas();desenhaCartela();onlDica();
}
function onlPlacas(){
  var d=dif(),L=limite(),joga=!J.fim,ele=J.ele,vezEle=joga&&ONL.vez===ONL.foco&&J.vez==="ele",nome=CFG.curto||"—",mais=ONL.P.length>2?' ▸':'';
  $("placas").innerHTML=
    '<button type="button" class="placa px'+(joga&&J.vez==="eu"?' vez':'')+(vendo==="eu"?' vendo':'')+'" data-v="eu"><span>Você'+(ONL.P[ONL.eu].fora?' ✖':'')+(ONL.ctl[ONL.eu]==='b'?' (bot)':'')+'</span><b>'+J.eu.tot+'</b></button>'+
    '<div class="placa px bomba'+(d>=.8*L?' perigo':'')+'"><span>Pressão</span><b>'+d+'/'+L+'</b><i class="barra"><i style="width:'+Math.min(100,100*d/L)+'%"></i></i></div>'+
    '<button type="button" class="placa px'+(vezEle?' vez':'')+(vendo==="ele"?' vendo':'')+'" data-v="ele"><span'+((nome+mais).length>8?' class="longo"':'')+'>'+nome+(ele.fora&&ele!==ONL.vazio?' ✖':'')+(ONL.ctl[ONL.foco]==='b'&&!ele.fora?' (bot)':'')+mais+'</span><b>'+ele.tot+'</b></button>'+
    '<div class="placa rodada px"><span>Rodada</span><b>'+Math.min(J.rod+1,RODADAS)+'/'+RODADAS+'</b></div>';
}
function onlDica(){
  if(!ONL||J.fim)return;
  var t,v=ONL.P[ONL.vez];
  if(ONL.vez<0)t="Todos sentando à mesa...";
  else if(ONL.P[ONL.eu].fora&&J.vez!=="eu")t="A garrafa estourou em você. Assistindo: vez de "+(v?v.nome:"")+".";
  else if(ONL.vez===ONL.eu&&ONL.ctl[ONL.eu]==="b")t="O bot está jogando por você. Você volta a jogar na sua próxima vez.";
  else if(J.vez!=="eu")t="Vez de <b>"+(v?v.nome:"")+"</b>"+(ONL.ctl[ONL.vez]==="b"?" (bot)":"")+"."+(vendo==="ele"&&ONL.foco!==ONL.vez?" Você está espiando "+CFG.nome+".":"");
  else t=null;
  var saiu=Object.keys(ONL.fora).map(Number).filter(function(i){return !ONL.P[i].fora&&ONL.ctl[i]!=="b"&&!onlTemMarca(i,"bot")}).map(function(i){var r=Math.max(0,Math.ceil((30000-ONL.fora[i])/1000));return ONL.P[i].nome+" saiu: o bot assume em "+r+" s"});
  if(saiu.length)t=(t?t+" · ":"")+saiu.join(" · ");
  if(t==null)return;
  $("dica").innerHTML="<span>"+t+"</span>";
}
function onlAcao(de,a,bot){if(!ONL)return;if(bot)(ONL.filaB[de]=ONL.filaB[de]||[]).push(a);else (ONL.fila[de]=ONL.fila[de]||[]).push(a);onlProcessa()}
/* ---------- quem saiu: contagem de 30 s, depois um bot assume a cartela; quem volta retoma na próxima vez ----------
   Só um aparelho (o primeiro da ordem que está presente) decide as jogadas do bot e manda para todos, como se fossem jogadas normais. */
function onlTemMarca(i,t){var b=ONL.filaB[i]||[];for(var k=0;k<b.length;k++)if(b[k].t===t)return true;return false}
function onlMarcas(i){   // consome as marcas de troca de controle que estão na frente da fila
  var h=ONL.fila[i]||[],b=ONL.filaB[i]||[];
  for(;;){
    if(ONL.ctl[i]!=="b"){if(!h.length&&b.length&&b[0].t==="bot"){b.shift();ONL.ctl[i]="b";continue}if(b.length&&b[0].t==="hum"){b.shift();continue}return}
    if(b.length&&b[0].t==="hum"){b.shift();ONL.ctl[i]="h";continue}if(b.length&&b[0].t==="bot"){b.shift();continue}return}
}
function onlProx(i){
  onlMarcas(i);var h=ONL.fila[i]||[],b=ONL.filaB[i]||[];
  if(ONL.ctl[i]==="b"){var a=b.length?b.shift():null;return a&&(a.t==="bot"||a.t==="hum")?onlProx(i):a}
  return h.length?h.shift():null;
}
function onlCtlFinal(i){var c=ONL.ctl[i]==="b"?"b":"h";(ONL.filaB[i]||[]).forEach(function(a){if(a.t==="bot")c="b";else if(a.t==="hum")c="h"});return c}
function onlEmite(i,a){a.q=i;(ONL.log=ONL.log||[]).length>300&&ONL.log.splice(0,100);ONL.log.push('em '+i+' '+a.t+(a.c!=null?a.c:'')+' r'+J.rod+' l'+J.lances+' v'+ONL.vez);try{ONL.env(a)}catch(e){}onlAcao(i,a,true)}
function onlPresenca(fora,host){
  if(!ONL||J.fim)return;ONL.fora=fora||{};
  /* quem comanda o bot: o primeiro da ordem que está presente e jogando ele mesmo (todos os aparelhos chegam ao mesmo) */
  var h=-1;for(var k=0;k<ONL.P.length&&h<0;k++){if(ONL.P[k].fora)continue;var pres=k===ONL.eu?!!host:ONL.fora[k]==null;if(pres&&onlCtlFinal(k)==="h")h=k}
  ONL.host=h===ONL.eu;
  if(ONL.host)ONL.P.forEach(function(p,i){
    if(i===ONL.eu||p.fora)return;var c=onlCtlFinal(i),saiu=ONL.fora[i]!=null;
    if(saiu&&ONL.fora[i]>=30000&&c==="h")onlEmite(i,{t:"bot"});
    else if(!saiu&&c==="b")onlEmite(i,{t:"hum"});
  });
  onlBotPasso();if(J.vez!=="eu")onlDica();
}
function onlBotPasso(){   // o bot (nível intermediário) decide a próxima jogada de quem está com ele
  if(!ONL||!ONL.host||J.fim||ONL.ocup)return;var i=ONL.vez;if(i<0||i===ONL.eu||ONL.P[i].fora)return;
  onlMarcas(i);if(ONL.ctl[i]!=="b"||(ONL.filaB[i]||[]).length||(ONL.fila[i]||[]).length)return;
  if(Date.now()<ONL.botT)return;ONL.botT=Date.now()+650;
  var P=ONL.P[i],alpha=0.6*(RODADAS-1-J.rod)/9,d,g;
  if(J.lances===0){d=[0,0,0,0,0].map(function(){return sorteia()});onlEmite(i,{t:"r",d:d,g:[false,false,false,false,false]});return}
  var r=J.lances<3?X1.decide(mask(P),J.dados,J.boca,3-J.lances,alpha):null;
  if(r&&r.fica&&Math.random()<0.15)r={fica:guardaIngenuo(J.dados)};   // intermediário: às vezes guarda do jeito simples
  if(r&&r.fica&&!r.fica.every(function(x){return x})){g=r.fica.slice();d=J.dados.map(function(v,k){return g[k]?v:sorteia()});onlEmite(i,{t:"r",d:d,g:g});return}
  var c=X1.decide(mask(P),J.dados,J.boca,0,alpha).casa;if(!(c>=0))for(c=0;c<10&&P.sc[CATS[c].id]!=null;c++);
  onlEmite(i,{t:"a",c:c});
}
setInterval(function(){try{onlBotPasso()}catch(e){}},300);
function onlEstado(){return ONL?{P:ONL.P,eu:ONL.eu,vez:ONL.vez,rod:J.rod,fim:!!J.fim,jv:J.vez,oc:ocupado,lan:J.lances,ocp:ONL.ocup,ctl:ONL.ctl,host:ONL.host,log:ONL.log,fb:Object.keys(ONL.filaB).map(function(k){return k+':'+ONL.filaB[k].map(function(a){return a.t}).join('')}),fh:Object.keys(ONL.fila).map(function(k){return k+':'+ONL.fila[k].map(function(a){return a.t}).join('')})}:null}
/*[eventos]*/ return {abrir:abrir,fechar:fechar,pintaVazia:pintaVazia,abrirOnline:abrirOnline,acao:onlAcao,pular:onlPula,presenca:onlPresenca,estado:onlEstado};
