
var CHEFES={4:1,5:1};
// jogo da velha: linhas da grade 3x3 (posições de ORDEM). VELHA = pontos por linha; LIN_ESP = linhas que um bom jogador
// fecha em média até a rodada k (simulação com o cérebro do X1, sem mirar nas linhas)
var VELHA=10,LINHAS=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7,9],[2,5,8],[0,4,8],[2,4,6]];   // a coluna do meio (Full, Seguida, Quadrada) também exige o General
var LIN_ESP=[0,0,0,.001,.003,.008,.022,.047,.091,.144];   // com a regra do valor máximo (quase só a coluna do meio sai)
// a casa só conta para a velha com o valor máximo: casa de número com os 5 dados naquela face; Full, Seguida e Quadrada valem se pontuarem
function casaCheia(id,d,p){if(!(p>0))return false;var n=+(/^u(\d)$/.exec(id)||[])[1];return n?d.filter(function(v){return v===n}).length===5:true}
function linhasDe(ch,ord){return LINHAS.filter(function(l){return l.every(function(k){return ch[ord[k]]})})}
function velhaGanho(ch,id){   // linhas que a casa id acabou de fechar
  var k=ORDEM.indexOf(id);if(k<0||!ch[id])return 0;
  return LINHAS.filter(function(l){return l.indexOf(k)>=0&&l.every(function(j){return ch[ORDEM[j]]})}).length*VELHA;
}
// Modo Noitada: fases de duelo, com a bomba do X1, no lugar da meta. rod = rodadas; l0 = limite inicial da bomba (cai até 25);
// pensa = quanto o adversário guarda casas boas para depois (0 = só pensa na rodada); forca = bônus nos pontos dele.
// Nomes genéricos e números provisórios (a simulação de balanceamento ainda vai ajustar). O visual de cada um: rivalPinta(), no bloco do X1.
var DUELOS={2:{look:0,nome:"Caco",rod:10,l0:75,pensa:0,erro:.95,forca:0,pod:""},   // dez/2026: iniciante — escolhas ruins (lei do Matraqueado: os pontos dos dados nunca são reduzidos)
            4:{look:1,nome:"Madame Oracular",curto:"Sra.Oracular",rod:10,l0:60,pensa:1,erro:.2,forca:0,pod:"Previsão · Neblina"},   // previsão 1x, neblina 2x
            5:{look:4,nome:"Black Cat",rod:10,l0:50,pensa:1,erro:0,forca:.1,pod:"Previsão · Mão leve · Tranca"}};   // chefe final, um pouco mais duro
function limitesDuelo(D){var out=[],i,x=(temPerso("capivara")?10+5*nivHab("capivara"):0)+5*nivel("pavio")+(CHEFES[R.fase]?8*nivel("frio"):0),g=1+.1*nivel("gelo");g*=D.escL||1;for(i=0;i<D.rod;i++)out.push(Math.round((Math.round((D.l0-(D.l0-25)*i/(D.rod-1))/5)*5+x)*g));return out}   // capivara: +10                          // chefe: 1 lance a menos; a meta cai na proporção do valor esperado desse lance
function abrePainelDuelo(){
  var D=DUELOS[R.fase],L=limitesDuelo(D),l=[mapaNoite(R.fase)];
  if(R.semfim)l.push('Rival com <b>×'+(1+D.forca).toFixed(1).replace(".",",")+'</b> nos pontos · seus pontos valem <b>×'+multAtual()+'</b>');
  abrePainel(R.fase>=FASES?"Chefe final: "+D.nome:R.chefe?"Chefe: "+D.nome:"Duelo: "+D.nome,l,[{txt:"COMEÇAR DUELO",cb:abrirDuelo}]);
}
function abrirDuelo(){
  var D=DUELOS[R.fase];var x1h=document.getElementById("x1");if(x1h)x1h.classList.toggle("sf",!!R.semfim);
  X1UI.abrir({tag:R.semfim?"M"+sfM():"D"+(DU_ORD.indexOf(R.fase)+1),rodadas:D.rod,limites:limitesDuelo(D),look:D.look,nome:D.nome,curto:D.curto,pensa:D.pensa,forca:D.forca,erro:D.erro,podTxt:D.pod,
    pontosEu:function(id,d,boca){var p=pontos(CATS.filter(function(c){return c.id===id})[0],d,boca);return M&&M.gor&&p>0?Math.round(p*(1+M.gor)):p},   // relíquias e gorjeta valem no duelo
    ext:extDuelo(),
    aoFim:fimDuelo,aoSair:function(){abrirInicio(false)}});
}
// tudo o que a noitada dá ao jogador, levado para o duelo: quarto lance, dados coloridos, itens, rolamento extra, combo de cores, consolação e gorjeta
function extDuelo(){
  return {
    lances:3+(M&&M.lance?1:0),velha:VELHA,tampa:nivel("tampa")>0,ptsIni:5*nivel("saca"),
    classeDado:function(i,v,lancou){var cl="";if(!M)return cl;
      M.gem.forEach(function(x){if(x.i===i){cl+=" m-gem";if(lancou&&v===x.f)cl+=" dup"}});
      if(M.verm===i){cl+=" m-verm";if(lancou&&v===1)cl+=" vale6"}if(M.azul===i)cl+=" m-azul";return cl},
    extraAoAnotar:function(id,p,d){var x=0,t=[],c;
      if(M&&M.consol&&p===0){x+=5;t.push("consolação")}
      c=p>0?comboCores(d):0;if(c){x+=c;t.push("cores")}
      if(x&&M&&M.gor)x=Math.round(x*(1+M.gor));
      return {pts:x,txt:t.join(" + ")}},
    itens:function(){return R.itens.map(function(id){var b=bonusPor(id);return {id:b.id,nome:b.nome,curto:b.curto,desc:b.desc,carta:b.carta||null,cor:RAR_COR[b.r]}})},
    gastaItem:function(i){R.itens.splice(i,1);salvaRun()},
    rolext:function(){return M&&M.rolext?{usado:!!R.rext}:null},
    bencaos:function(){return R.relics.map(function(id){var b=bonusPor(id);return {nome:b.nome,desc:b.desc,cor:RAR_COR[b.r]}})},
    usaRext:function(){R.rext=true;salvaRun()},
    perso:function(){var id=R.perso||"capivara";return {id:id,curto:({capivara:"Calma",tamandua:"Língua",arara:"Olho vivo",lobo:"Notívago",onca:"Rainha",purim:"Faro"})[id]||"Bênçãos"}}
  };
}
function fimDuelo(res){
  if(!R)return;
  R.duelo={res:res};R.hist.push({f:R.fase,pts:res.eu,alvo:res.ele,duelo:1});salvaRun();
  
  if(res.vence&&R.semfim){var sd=R.salas[R.fase]||{};sfRecompensa(sd.tipo==="chefe"?2:(sd.niv||0))}   // recompensa do rival: fraco Bronze, médio Prata, forte/chefe Ouro
  if(res.vence){ganhaFichas(3+(res.bomba?2:0));contaSt("duelos");contaSt("fases");
    if(nivel("garcom")&&R.itens.length<MAX_ITENS){var ic=BONUS.filter(function(b){return b.t==="item"&&b.r==="c"});if(ic.length){R.itens.push(ic[Math.floor(Math.random()*ic.length)].id);salvaRun()}}}
  if(!res.vence)encerraRun(false,res.eu);
  else if(R.fase>=FASES||(R.semfim&&sfM()>=SF_MESAS))encerraRun(true,res.eu);
  else{   // venceu: segue para a próxima etapa (o caça-níquel agora é uma das mesas da Noitada sem fim)
    var D=DUELOS[R.fase],prox=DUELOS[R.fase+1];R.fase++;R.estado="entre";salvaRun();somFim();clarao("#e3b341");
    abrePainel("Venceu "+D.nome+"!",['<span class="pn-meta"><b>'+res.eu+'</b> × '+res.ele+'</span>'+(res.bomba?"A garrafa estourou do outro lado!":""),R.semfim?R.recTxt||"":"",!R.semfim&&prox?"Agora: "+(CHEFES[R.fase]?"chefe ":"duelo com ")+"<b>"+prox.nome+"</b>.":""].filter(Boolean),[{txt:"CONTINUAR",cb:function(){if(R)comecaFase(true)}}]);
  }
}

// ---------- noitada em mesas: nomes das etapas ----------
var DU_ORD=[2,4,5];
