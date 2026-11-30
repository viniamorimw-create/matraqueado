

/* ---------- pixel art ---------- */
var panoTema=null;
function pintaPano(tema){   // tema "sf": tons de aquário da verdadeira KAT4 House (Noitada sem fim)
  tema=tema||"";if(panoTema===tema)return;panoTema=tema;
  var c=$("pano"),g=c.getContext("2d"),W=c.width,H=c.height;
  var cores=tema==="sf"?["#06161d","#082029","#0b2c35","#0f3a42","#134950","#18575d"]:["#3b1320","#4a141f","#5d161d","#6e181e","#7d1b20","#8a1f23"];
  for(var y=0;y<H;y++)for(var x=0;x<W;x++){
    var u=x/W,v=y/H*1.8;
    var a=Math.sin(u*6+2*Math.sin(v*5+1))+Math.sin(v*7+2.5*Math.sin(u*4-.5))+.6*Math.sin((u+v)*9+Math.sin(u*8));
    var r=Math.sin(x*12.9898+y*78.233)*43758.5453;r=(r-Math.floor(r)-.5)*.3;
    a+=r;
    var k=a<-1.5?0:a<-.9?1:a<-.3?2:a<.5?3:a<1.4?4:5;
    g.fillStyle=cores[k];g.fillRect(x,y,1,1);
  }
  try{
    var m=document.createElement("canvas");m.width=96;m.height=60;
    m.getContext("2d").drawImage(c,0,40,96,60,0,0,96,60);
    var mg=m.getContext("2d");mg.fillStyle=tema==="sf"?"rgba(10,70,80,.45)":"rgba(120,16,20,.45)";mg.fillRect(0,0,96,60);
    $("mesa").style.backgroundImage="url("+m.toDataURL()+")";
    var u="url("+c.toDataURL()+")";$("inicio").style.backgroundImage=u;$("regras").style.backgroundImage=u;$("painel").style.backgroundImage=u;$("slot").style.backgroundImage=u;
  }catch(e){}
}
function pintaGatos(){
  var gato=[
    "..k..........k..",
    ".kkk........kkk.",
    ".kkkk......kkkk.",
    ".kkkkkkkkkkkkkk.",
    "kkkkkkkwwkkkkkkk",
    "kwwkkkkwwkkkkwwk",
    "kkwwwkwwwwkwwwkk",
    "kkkkkkwwwwkkkkkk",
    ".kkkkwwwwwwkkkk.",
    ".kkkwwwrrwwwkkk.",
    "..kwwwwrrwwwwk..",
    "...kwwkwwkwwk...",
    "....kkkkkkkk...."];
  var cs=document.querySelectorAll(".gato");
  for(var i=0;i<cs.length;i++){var g=cs[i].getContext("2d");g.save();g.translate(1,1);mapa(cs[i],[],{});
    gato.forEach(function(l,y){for(var x=0;x<l.length;x++){var p={k:"#09090d",w:"#ffffff",r:"#ff252d"}[l[x]];if(p){g.fillStyle=p;g.fillRect(x,y,1,1)}}});g.restore()}
}
function mapa(cv,linhas,pal){
  var g=cv.getContext("2d");
  linhas.forEach(function(l,y){for(var x=0;x<l.length;x++){var p=pal[l[x]];if(p){g.fillStyle=p;g.fillRect(x,y,1,1)}}});
}
function pintaFeltro(){
  var c=document.createElement("canvas"),g=c.getContext("2d"),cores=["#8f131a","#941520","#8a1118","#99161f","#8f131a"],x,y;c.width=48;c.height=48;
  for(y=0;y<48;y++)for(x=0;x<48;x++){g.fillStyle=cores[Math.floor(Math.random()*cores.length)];g.fillRect(x,y,1,1)}
  try{document.documentElement.style.setProperty("--fundo","url("+c.toDataURL()+")")}catch(e){}
}
function pintaEnfeites(){pintaGatos();pintaCopo();pintaPata();pintaFeltro()}

var DADOS_ARTE={"faces": "assets/dados/faces.png?d98d1cde", "copo": "assets/home/bt_classico_icone_2.png?6ea508ae", "copoN": 1, "pata": "assets/dados/pata.png?ad28e126", "pataN": 2};
var ARTE_COPO=null;
function pintaCopo(){                              // copo em pé, 96x96 dentro do canvas 104x112 (4x), apoiado embaixo
  function poe(){var c=$("copo"),g=c.getContext("2d");g.clearRect(0,0,104,112);g.drawImage(ARTE_COPO,0,0,96,96,4,8,96,96)}
  if(ARTE_COPO&&ARTE_COPO.complete){poe();return}
  ARTE_COPO=new Image();ARTE_COPO.onload=poe;ARTE_COPO.src=DADOS_ARTE.copo;
}
function pintaPata(){                              // patinha do JOGAR: normal e apertada (quadros 1 e 2 da folha)
  var im=new Image();
  im.onload=function(){
    var w=im.width/DADOS_ARTE.pataN,h=im.height;
    [["--pata",0],["--pata2",1]].forEach(function(x){
      var c=document.createElement("canvas");c.width=w;c.height=h;c.getContext("2d").drawImage(im,x[1]*w,0,w,h,0,0,w,h);
      try{document.documentElement.style.setProperty(x[0],"url("+c.toDataURL()+")")}catch(e){}
    });
  };
  im.src=DADOS_ARTE.pata;
}
