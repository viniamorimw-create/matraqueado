/* ---------- adversários: um personagem desenhado inteiro para cada duelo ----------
   Cena de 195×92: a mesa começa em y=52, a luminária fica no alto do centro (x 84–110, y 0–13).
   rivalPinta(look, est): look 0..4; est = {abre (0..1, piscada), humor ("normal"|"bravo"|"calmo"|"tenso"), ox (para onde olha), morto, t}.
   Os nomes são provisórios (genéricos); o visual também é um ponto de partida para o Ariel redesenhar. */
var RIVAIS=[
  {nome:"Rival 1",pele:"#b5805a",sombra:"#7c5138"},        // fase 4: boné virado, bigode, regata
  {nome:"Chefe 1",pele:"#c99272",sombra:"#8a5e46"},        // fase 5: lenço, brincos de argola, xale
  {nome:"Rival 2",pele:"#a8775a",sombra:"#6e4b38"},        // fase 8: gorro, máscara, camisa listrada
  {nome:"Rival 3",pele:"#c97c5e",sombra:"#8a4f3a"},        // fase 9: careca, nariz vermelho, camisa florida
  {nome:"Chefe final",pele:"#3a3540",sombra:"#24212a"}     // fase 10: o gato dono do bar, de gravata, corrente de ouro e charuto
];
function linhaC(y,w,c){px(97-w/2,y,w,1,c)}                  // uma linha horizontal centrada
function cabeca(p,y0,larg){                                  // cabeça redonda de humano
  var L=larg||[10,14,16,18,18,18,18,18,18,18,18,18,18,18,17,16,15,13,11,8],i;
  for(i=0;i<L.length;i++){linhaC(y0+i,L[i],p.pele);px(97+L[i]/2-2,y0+i,2,1,p.sombra)}   // sombra do lado direito
  px(88,y0+9,1,4,p.sombra);px(105,y0+9,2,4,p.sombra);       // orelhas
  return y0;
}
function ombros(cor,escura,y0){                              // tronco até a mesa
  for(var y=y0;y<64;y++){var w=34+Math.min(22,(y-y0)*2.2);linhaC(y,w,cor);px(97-w/2,y,2,1,escura);px(97+w/2-2,y,2,1,escura)}
}
function olhos(e,y,cor){                                     // olhos de gente: 3×2, pupila acompanha a bomba
  var c=cor||"#f3e6cc",ox=Math.max(-1,Math.min(1,e.ox));
  if(e.morto){px(91,y,1,1,"#555");px(93,y,1,1,"#555");px(92,y+1,1,1,"#555");px(91,y+2,1,1,"#555");px(93,y+2,1,1,"#555");
             px(101,y,1,1,"#555");px(103,y,1,1,"#555");px(102,y+1,1,1,"#555");px(101,y+2,1,1,"#555");px(103,y+2,1,1,"#555");return}
  if(e.abre<.5){px(91,y+1,3,1,"#2a1612");px(101,y+1,3,1,"#2a1612");return}
  var meio=e.humor==="calmo"||e.sono;                        // olhos meio fechados
  px(91,y+(meio?1:0),3,meio?1:2,c);px(101,y+(meio?1:0),3,meio?1:2,c);
  px(92+ox,y+(meio?1:0),1,meio?1:2,"#120808");px(102+ox,y+(meio?1:0),1,meio?1:2,"#120808");
}
function sobrancelhas(e,y,cor){
  var c=cor||"#2a1612";
  if(e.humor==="bravo"){px(90,y,1,1,c);px(91,y+1,3,1,c);px(104,y,1,1,c);px(101,y+1,3,1,c)}
  else if(e.humor==="tenso"){px(91,y-1,3,1,c);px(101,y-1,3,1,c);px(90,y,1,1,c);px(104,y,1,1,c)}
  else px(91,y,3,1,c),px(101,y,3,1,c);
}
function boca(e,y,cor){
  var c=cor||"#4a1c18";
  if(e.morto){px(95,y,5,1,"#555");return}
  if(e.humor==="calmo"){px(94,y,1,1,c);px(95,y+1,5,1,c);px(100,y,1,1,c)}           // sorriso
  else if(e.humor==="bravo"){px(94,y+1,1,1,c);px(95,y,5,1,c);px(100,y+1,1,1,c)}    // cara fechada
  else if(e.humor==="tenso"){px(95,y,5,1,c);px(96,y+1,1,1,c);px(98,y+1,1,1,c)}     // boca tremida
  else px(95,y,5,1,c);
}
function suor(e,x,y){if(e.humor==="tenso"&&!e.morto){var k=Math.floor(e.t*3)%3;px(x,y+k,1,2,"#9fd4ff")}}

function rival0(e){   // boné virado pra frente, bigode, regata branca
  var p=RIVAIS[0];
  ombros(p.pele,p.sombra,39);
  for(var y=41;y<53;y++){var w=18+Math.min(8,(y-41));linhaC(y,w,"#cfc4ae");px(97-w/2,y,1,1,"#9a8f7a")}   // regata
  px(87,39,3,3,"#cfc4ae");px(105,39,3,3,"#cfc4ae");                    // alças
  px(93,35,9,5,p.sombra);                                              // pescoço
  cabeca(p,16);
  for(var i=0;i<6;i++)linhaC(14+i,[12,16,18,20,20,20].at(i),"#a81c22");   // boné
  px(86,20,24,2,"#7a1418");px(84,21,8,1,"#5a0f12");                    // aba
  px(96,15,3,2,"#e3b341");                                             // botão do boné
  olhos(e,25);sobrancelhas(e,23);
  px(93,30,9,2,"#2a1810");px(92,31,2,1,"#2a1810");px(101,31,2,1,"#2a1810");   // bigode
  boca(e,33);suor(e,106,22);
}
function rival1(e){   // cartomante: cabelo comprido, lenço roxo, argolas douradas, xale
  var p=RIVAIS[1],y;
  for(y=18;y<46;y++)linhaC(y,26-Math.max(0,(y-38)),"#1a0f14");         // cabelo atrás
  ombros("#3c1a4a","#24102e",40);
  for(y=44;y<53;y+=2)for(var x=72;x<124;x+=4)px(x,y,1,1,"#e3b341");   // franja do xale
  px(93,35,9,5,p.sombra);
  cabeca(p,16);
  for(var i=0;i<7;i++)linhaC(13+i,[14,18,20,22,22,22,22].at(i),"#6a2a8a");   // lenço
  px(85,18,26,2,"#4a1a62");px(108,19,4,6,"#6a2a8a");px(110,24,3,4,"#4a1a62");   // nó do lenço
  for(i=0;i<5;i++)px(89+i*4,15+(i%2)*2,1,1,"#e3b341");
  px(86,30,2,4,"#e3b341");px(86,33,3,1,"#e3b341");px(107,30,2,4,"#e3b341");px(106,33,3,1,"#e3b341");   // argolas
  olhos(e,25);px(90,24,5,1,"#120808");px(100,24,5,1,"#120808");      // delineado
  if(e.humor==="bravo"){px(90,22,1,1,"#2a1612");px(91,23,3,1,"#2a1612");px(104,22,1,1,"#2a1612");px(101,23,3,1,"#2a1612")}
  boca(e,32,"#a81c22");suor(e,105,21);
}
function rival2(e){   // ladrão: gorro, máscara nos olhos, barba por fazer, camisa listrada
  var p=RIVAIS[2],y;
  ombros("#1e1e26","#121218",39);
  for(y=41;y<53;y+=3){var w=34+Math.min(22,(y-39)*2.2);linhaC(y,w-4,"#d9d2c2")}   // listras
  px(93,35,9,5,p.sombra);
  cabeca(p,16);
  for(var i=0;i<7;i++)linhaC(12+i,[10,14,16,18,20,20,20].at(i),"#1b1b22");   // gorro
  linhaC(18,22,"#2c2c36");linhaC(19,22,"#2c2c36");px(95,11,5,2,"#2c2c36");
  px(86,23,24,5,"#0c0c10");px(84,24,3,2,"#0c0c10");px(109,24,3,2,"#0c0c10");   // máscara
  for(i=0;i<9;i++)px(90+((i*5)%15),31+(i%3)*2,1,1,"#5a4234");        // barba por fazer
  olhos(e,24);
  if(e.humor==="bravo"){px(90,22,4,1,"#0c0c10");px(101,22,4,1,"#0c0c10")}
  boca(e,32);suor(e,106,20);
}
function rival3(e){   // bêbado: careca com tufos, nariz vermelho, olho caído, camisa florida aberta
  var p=RIVAIS[3],y,i;
  ombros("#c8641c","#8a4212",39);
  for(i=0;i<14;i++)px(72+((i*11)%50),41+((i*7)%11),2,2,i%2?"#f2c94c":"#e86a8a");   // flores
  for(y=39;y<53;y++)linhaC(y,Math.max(2,10-(y-39)),p.pele);            // peito na gola aberta
  px(93,35,9,5,p.sombra);
  cabeca(p,17,[12,15,17,18,18,18,18,18,18,18,18,18,18,18,17,16,15,13,11,8]);
  px(87,22,3,6,"#9a958a");px(105,22,3,6,"#9a958a");px(88,20,2,2,"#9a958a");px(105,20,2,2,"#9a958a");   // tufos
  px(91,18,4,1,"#e8a184");                                             // brilho da careca
  px(90,30,4,2,"#d9606a");px(101,30,4,2,"#d9606a");                    // bochecha corada
  e.sono=true;olhos(e,26);e.sono=false;
  if(e.humor!=="bravo")px(91,25,3,1,p.sombra),px(101,25,3,1,p.sombra);else sobrancelhas(e,24,"#6a5a4a");
  px(96,28,3,3,"#d8323a");px(96,28,1,1,"#ff8a8a");                     // nariz vermelho
  boca(e,33);suor(e,107,22);
}
function rival4(e){   // o gato, dono do bar: gravata borboleta, terno, corrente de ouro, charuto
  var p=RIVAIS[4],y,i;
  ombros("#141218","#0a090c",42);
  for(y=44;y<53;y++)linhaC(y,Math.max(2,(y-43)*1.6),"#d9d2c2");        // camisa
  px(92,43,11,4,"#a81c22");px(96,44,3,2,"#e04048");                    // gravata borboleta
  g.fillStyle=p.pele;g.beginPath();g.ellipse(97,32,23,13,0,0,7);g.fill();   // cabeça
  g.beginPath();g.moveTo(76,28);g.lineTo(78,10);g.lineTo(90,22);g.fill();g.beginPath();g.moveTo(118,28);g.lineTo(116,10);g.lineTo(104,22);g.fill();
  px(79,15,3,6,"#6a3a4a");px(113,15,3,6,"#6a3a4a");                    // dentro das orelhas
  g.fillStyle="#57505e";g.beginPath();g.ellipse(97,38,9,5,0,0,7);g.fill();   // focinho
  px(95,35,5,2,"#d98aa0");                                             // nariz
  for(i=0;i<3;i++){px(74,35+i*2,10,1,"#8a8494");px(111,35+i*2,10,1,"#8a8494")}   // bigodes
  for(i=0;i<9;i++)px(86+i*3,48+Math.abs(i-4)*.6,2,1,"#e3b341");px(96,50,3,3,"#e3b341");   // corrente de ouro
  if(!e.morto){px(103,40,9,2,"#8a5a3a");px(112,40,2,2,Math.floor(e.t*4)%2?"#ff7a1e":"#ffd23e");   // charuto aceso
    for(i=0;i<3;i++){var fu=(e.t*6+i*5)%15;px(113+Math.sin(e.t*2+i)*2,38-fu,2,2,"rgba(150,150,160,"+(.35*(1-fu/15))+")")}}
  if(e.morto){px(84,29,6,1,"#555");px(86,27,2,5,"#555");px(104,29,6,1,"#555");px(106,27,2,5,"#555");return}
  if(e.abre>.2){olho(86,29,-1,e.abre*.8,e.humor,e.ox,0);olho(108,29,1,e.abre*.8,e.humor,e.ox,0)}
  else{px(80,29,12,1,"#c9781f");px(102,29,12,1,"#c9781f")}
  if(e.humor==="calmo"){px(93,42,2,1,"#0a0608");px(95,43,5,1,"#0a0608");px(100,42,2,1,"#0a0608")}
  suor(e,118,24);
}
/* arte pronta (folha de 6 expressões feita a partir da arte do ChatGPT): quando existe, entra no lugar do desenho por código.
   Quadros: 0 neutro · 1 olhos fechados · 2 bravo · 3 sorrindo · 4 tenso · 5 chamuscado. sprCarrega() fica em rivais_arte.js */
var SPR={},SPR_Y=1;
function sprCarrega(look,src,w,h){var im=new Image();SPR[look]={img:im,w:w,h:h||w,ok:false};im.onload=function(){SPR[look].ok=true};im.src=src}
function rivalArte(look,e){
  var s=SPR[look];if(!s||!s.ok)return false;
  if(e.morto&&QUEDA[look]&&CENA.boom){var Qd=QUEDA[look],el=performance.now()-CENA.boom.t0,T=Qd.img.length===7?[0,150,330,520,700,950,1300]:[0,150,330,520,700,880,1060,1300],TL=2900,TU=600;
    if(el<TL){var f=0;for(var i=0;i<T.length;i++)if(el>=T[i])f=i;var im=Qd.img[f];
      if(im.complete&&im.naturalWidth){g.save();g.beginPath();g.rect(0,0,195,58);g.clip();g.imageSmoothingEnabled=false;g.drawImage(im,Math.round(99-Qd.w/2),58-Qd.h+3-(f>=Qd.img.length-2?2:0),Qd.w,Qd.h);g.restore()}
      return true}
    var u=Math.min(1,(el-TL)/TU),dy=Math.round((1-u)*s.h);
    g.save();g.beginPath();g.rect(0,0,195,58);g.clip();g.imageSmoothingEnabled=false;g.drawImage(s.img,0,0,s.w,s.h,Math.round(97-s.w/2),SPR_Y+dy,s.w,s.h);g.restore();
    return true}
  var q=e.morto?(QUEDA[look]?0:2):(e.vence&&s.img.naturalWidth>=7*s.w)?6:e.abre<.5?1:e.humor==="bravo"?2:e.humor==="calmo"?3:e.humor==="tenso"?4:0,
      dy=e.morto?0:(Math.sin(e.t*1.8)>.2?1:0);                 // respira: sobe e desce 1 pixel
  var gl=g.createRadialGradient(97,26,4,97,26,38);gl.addColorStop(0,"rgba(255,96,60,.22)");gl.addColorStop(1,"rgba(255,96,60,0)");
  g.fillStyle=gl;g.fillRect(55,0,85,53);                        // brilho da luminária atrás dele: separa a silhueta do fundo escuro
  g.imageSmoothingEnabled=false;
  g.drawImage(s.img,q*s.w,0,s.w,s.h,Math.round(97-s.w/2),SPR_Y+dy,s.w,s.h);
  if(e.humor==="tenso"&&!e.morto){var k=Math.floor(e.t*3)%4;px(112,22+k*2,1,2,"#9fd4ff")}   // gota de suor escorrendo
  return true;
}
function rivalPinta(look,e){
  var arte=rivalArte(look,e);
  if(!arte){g.save();g.translate(0,-6);[rival0,rival1,rival2,rival3,rival4].at(look)(e);g.restore()}
   // chamuscado pela bomba (a arte já vem chamuscada)
  else if(!arte){var gr=g.createLinearGradient(0,10,0,53);gr.addColorStop(0,"rgba(5,5,7,0)");gr.addColorStop(1,"rgba(5,5,7,.45)");g.fillStyle=gr;g.fillRect(64,10,68,47)}   // a luz da luminária cai de cima
}
function rivalNaMesa(look,e){   // o que fica na frente da mesa
  if(look===3){px(122,42,4,15,"#1f5a2a");px(123,38,2,5,"#1f5a2a");px(122,37,4,1,"#c9a24a");px(123,46,2,6,"#e3d9b0")}   // garrafa do bêbado
}

// folhas de expressões dos adversários (PNG embutido; gerado em /home/claude/arte com corta.py)
// sprCarrega(look, png, largura, altura do quadro)
sprCarrega(0,"assets/rivais/expressoes_rival1_vira-lata.png?9a1dc129",56,57);
sprCarrega(4,"assets/rivais/expressoes_chefe_final_black-cat.png?b75fa6e0",56,59);
sprCarrega(2,"assets/rivais/expressoes_rival2_guaxinim.png?7e752556",56,60);
sprCarrega(1,"assets/rivais/expressoes_chefe1_coruja.png?5f9e3dd3",56,62);

