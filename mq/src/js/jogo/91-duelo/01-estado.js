
/* ---------- estado ---------- */
function novo(){
  ficha++;                                     // invalida qualquer jogada antiga que ainda esteja em andamento
  J={rod:0,vez:"eu",eu:{sc:{},tot:(E().ptsIni|0)},ele:{sc:{},tot:0},dados:[0,0,0,0,0],guard:[false,false,false,false,false],lances:0,boca:false,fim:null,nova:null,extra:0,carta:null,modo:-1};
  vendo="eu";ocupado=false;
  CENA.alvo=Math.PI;CENA.ang=Math.PI;CENA.vel=0;CENA.boom=null;CENA.morto=null;CENA.dadosDele=null;CENA.balao=null;CENA.chega=CHG[CFG.look]?{t0:CENA.t}:null;INTRO=null;if(CFG.look===4&&CHG[4])introInicia();   // o chefe final tem abertura
  $("tela").hidden=true;$("tela").classList.remove("quem");J.primeiro="eu";ocupado=true;desenha();quemComeca();
}
function mask(q){var m=0,i;for(i=0;i<10;i++)if(q.sc[CATS[i].id]==null)m|=1<<i;return m}
function dif(){return Math.abs(J.eu.tot-J.ele.tot)}
function limite(){return LIMITES[Math.min(J.rod,RODADAS-1)]}
