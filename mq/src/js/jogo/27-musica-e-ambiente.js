

// ---------- música ambiente (jazz 8-bit original, gerado por código) ----------
var MUS={on:true,vol:.16,tocando:false,ctx:null,saida:null,prox:0,passo:0,tema:0,volta:0,timer:null,ondas:{},ruido:null,frase:0};
var TEMAS=[
  {nome:"Balcão",bpm:118,swing:.62,estilo:"swing",tom:53,   // Fá
   acordes:[["m7",7],["7",0],["maj7",0],["m7",9],["m7",7],["7",0],["maj7",0],["7",0],["maj7",5],["m6",5],["m7",4],["7",9],["m7",7],["7",0],["maj7",0],["7",7]]},
  {nome:"Fumaça",bpm:82,swing:.66,estilo:"blues",tom:46,   // Si bemol
   acordes:[["7",0],["7",5],["7",0],["7",0],["7",5],["7",5],["7",0],["7",9],["m7",2],["7",7],["7",0],["7",7]]},
  {nome:"Saideira",bpm:108,swing:.5,estilo:"bossa",tom:48,   // Dó
   acordes:[["maj7",0],["maj7",0],["7",2],["7",2],["m7",2],["7",7],["maj7",0],["7",7],["m7",4],["7",9],["m7",2],["7",7],["maj7",0],["m7",9],["m7",2],["7",7]]}];
var TIPOS={maj7:[0,4,7,11],m7:[0,3,7,10],"7":[0,4,7,10],m6:[0,3,7,9]};
function mHz(m){return 440*Math.pow(2,(m-69)/12)}
function musMonta(c){
  var ent=c.createGain(),lp=c.createBiquadFilter(),g=c.createGain(),conv=c.createConvolver(),seco=c.createGain(),mol=c.createGain();
  lp.type="lowpass";lp.frequency.value=2200;lp.Q.value=.4;
  var n=Math.floor(c.sampleRate*1.4),b=c.createBuffer(2,n,c.sampleRate);   // "eco de salão": ruído que se apaga
  for(var ch=0;ch<2;ch++){var d=b.getChannelData(ch);for(var i=0;i<n;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/n,3)}
  conv.buffer=b;seco.gain.value=.75;mol.gain.value=.35;
  ent.connect(lp);lp.connect(seco);lp.connect(conv);conv.connect(mol);seco.connect(g);mol.connect(g);g.connect(c.destination);
  g.gain.value=0;MUS.ganho=g;MUS.saida=ent;
  var rb=c.createBuffer(1,c.sampleRate*.3,c.sampleRate),rd=rb.getChannelData(0);for(var j=0;j<rd.length;j++)rd[j]=Math.random()*2-1;MUS.ruido=rb;
}
function musPan(no,pan){var c=MUS.ctx;if(c.createStereoPanner&&pan){var p=c.createStereoPanner();p.pan.value=pan;no.connect(p);p.connect(MUS.saida)}else no.connect(MUS.saida)}
function musBaixo(t,m,dur,vol){   // contrabaixo: senoide + harmônico, beliscado, abafado
  var c=MUS.ctx,f=mHz(m),o1=c.createOscillator(),o2=c.createOscillator(),g2=c.createGain(),lp=c.createBiquadFilter(),g=c.createGain();
  o1.type="sine";o2.type="triangle";o1.frequency.value=f;o2.frequency.value=f*2;g2.gain.value=.35;
  lp.type="lowpass";lp.frequency.setValueAtTime(1400,t);lp.frequency.exponentialRampToValueAtTime(500,t+.25);
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(vol,t+.012);g.gain.exponentialRampToValueAtTime(vol*.35,t+dur*.8);g.gain.exponentialRampToValueAtTime(.0005,t+dur+.08);
  o1.connect(lp);o2.connect(g2);g2.connect(lp);lp.connect(g);musPan(g,-.12);
  o1.start(t);o2.start(t);o1.stop(t+dur+.1);o2.stop(t+dur+.1)}
function musPiano(t,m,dur,vol,pan){   // piano elétrico (FM, estilo Rhodes)
  var c=MUS.ctx,f=mHz(m),car=c.createOscillator(),mod=c.createOscillator(),mg=c.createGain(),g=c.createGain();
  car.type="sine";mod.type="sine";car.frequency.value=f;mod.frequency.value=f;
  mg.gain.setValueAtTime(f*2.2,t);mg.gain.exponentialRampToValueAtTime(f*.15,t+.35);
  mod.connect(mg);mg.connect(car.frequency);
  var fim=t+Math.max(dur,.25);
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(vol,t+.006);g.gain.exponentialRampToValueAtTime(vol*.45,t+.5);g.gain.setValueAtTime(vol*.45,fim);g.gain.exponentialRampToValueAtTime(.0005,fim+.25);
  car.connect(g);musPan(g,pan==null?.18:pan);car.start(t);mod.start(t);car.stop(fim+.3);mod.stop(fim+.3)}
function musSax(t,m,dur,vol){   // sax: dente de serra filtrado, com "sopro", escorregada e vibrato
  var c=MUS.ctx,f=mHz(m),o=c.createOscillator(),lp=c.createBiquadFilter(),g=c.createGain(),lfo=c.createOscillator(),lg=c.createGain();
  o.type="sawtooth";o.frequency.setValueAtTime(f*.985,t);o.frequency.exponentialRampToValueAtTime(f,t+.05);
  lfo.frequency.value=5.3;lg.gain.setValueAtTime(0,t);lg.gain.linearRampToValueAtTime(f*.006,t+Math.min(.25,dur));lfo.connect(lg);lg.connect(o.frequency);
  lp.type="lowpass";lp.Q.value=2.5;lp.frequency.setValueAtTime(700,t);lp.frequency.linearRampToValueAtTime(2300,t+.06);lp.frequency.exponentialRampToValueAtTime(1300,t+dur);
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(vol,t+.035);g.gain.setValueAtTime(vol*.85,t+dur*.7);g.gain.exponentialRampToValueAtTime(.0005,t+dur+.06);
  o.connect(lp);lp.connect(g);musPan(g,.22);o.start(t);lfo.start(t);o.stop(t+dur+.08);lfo.stop(t+dur+.08);
  musRuido(t,.05,vol*.25,2500,"bandpass")}   // sopro no começo da nota
function musGuitarra(t,m,dur,vol,desliza){   // guitarra de jazz: corda beliscada (filtro que fecha rápido), timbre redondo de caixa, vibrato nas notas longas
  var c=MUS.ctx,f=mHz(m),o1=c.createOscillator(),o2=c.createOscillator(),g2=c.createGain(),lp=c.createBiquadFilter(),cx=c.createBiquadFilter(),g=c.createGain();
  o1.type="sawtooth";o2.type="triangle";g2.gain.value=.6;
  if(desliza){o1.frequency.setValueAtTime(f*.944,t);o1.frequency.linearRampToValueAtTime(f,t+.08);o2.frequency.setValueAtTime(f*.944,t);o2.frequency.linearRampToValueAtTime(f,t+.08)}
  else{o1.frequency.setValueAtTime(f,t);o2.frequency.setValueAtTime(f,t)}
  if(dur>.45){var lfo=c.createOscillator(),lg=c.createGain();lfo.frequency.value=5;lg.gain.setValueAtTime(0,t);lg.gain.linearRampToValueAtTime(0,t+.25);lg.gain.linearRampToValueAtTime(f*.008,t+.6);
    lfo.connect(lg);lg.connect(o1.frequency);lg.connect(o2.frequency);lfo.start(t);lfo.stop(t+dur+.2)}
  lp.type="lowpass";lp.Q.value=1.2;lp.frequency.setValueAtTime(3800,t);lp.frequency.exponentialRampToValueAtTime(1100,t+.25);lp.frequency.exponentialRampToValueAtTime(800,t+dur+.1);
  cx.type="peaking";cx.frequency.value=220;cx.Q.value=1;cx.gain.value=5;
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(vol,t+.004);g.gain.exponentialRampToValueAtTime(vol*.45,t+.3);g.gain.setValueAtTime(vol*.45,t+dur);g.gain.exponentialRampToValueAtTime(.0005,t+dur+.15);
  o1.connect(lp);o2.connect(g2);g2.connect(lp);lp.connect(cx);cx.connect(g);musPan(g,.05);
  o1.start(t);o2.start(t);o1.stop(t+dur+.2);o2.stop(t+dur+.2)}
var ESCALAS={maj7:[0,2,4,7,9,11],m7:[0,2,3,5,7,9,10],"7":[0,2,4,5,7,9,10],m6:[0,2,3,5,7,9]};
function musEncaixa(m,A){var sc=ESCALAS[A.tipo]||ESCALAS["7"],best=m,bd=99,k,o;for(o=-1;o<=1;o++)for(k=0;k<sc.length;k++){var x=A.r+sc[k]+12*(Math.round((m-A.r)/12)+o),dd=Math.abs(x-m);if(dd<bd){bd=dd;best=x}}return best}
function musAlvo(A,perto){var alvos=[A.iv[1],A.iv[3],A.iv[0]],best=null,bd=99;alvos.forEach(function(iv){for(var o=-1;o<=1;o++){var x=A.r+iv+12*(Math.round((perto-A.r)/12)+o),dd=Math.abs(x-perto);if(x>=60&&x<=79&&dd<bd){bd=dd;best=x}}});return best===null?perto:best}
var RITMOS=[[0,2,3,4,6],[0,1,2,4,5],[1,2,3,5,6],[0,3,4,6],[0,2,4,5,6,7]],CONTORNOS=[[1,1,-2,1,2],[2,-1,-1,2,1],[-1,-1,2,1,-2],[1,2,-1,-2,1]];
function musSolo(T,A,tempo,seis){   // solo melódico em frases de 4 compassos: motivo, variação, motivo no acorde novo, resolução
  var S=MUS.solo||(MUS.solo={ult:70,rit:null,con:null}),fase=MUS.passo%4,k,m,notas;
  if(fase===0){S.rit=RITMOS[Math.floor(Math.random()*RITMOS.length)];S.con=CONTORNOS[Math.floor(Math.random()*CONTORNOS.length)]}
  var rit=fase===3?[0,2,4]:S.rit,con=fase===1?S.con.map(function(x){return -x}):S.con;
  m=musAlvo(A,S.ult);notas=[];
  for(k=0;k<rit.length;k++){if(k>0)m=musEncaixa(m+con[(k-1)%con.length],A);while(m>79)m-=12;while(m<60)m+=12;notas.push(m)}
  if(fase===1||fase===3)notas[notas.length-1]=musAlvo(A,notas[notas.length-1]);   // fecha a frase numa nota do acorde
  for(k=0;k<rit.length;k++){var ultima=k===rit.length-1,d=ultima?(fase===1||fase===3?seis*2.6:seis*1.1):((rit[k+1]-rit[k])*seis*.5*1.05);
    musGuitarra(tempo(rit[k]),notas[k],d,.12,ultima&&Math.random()<.5)}
  S.ult=notas[notas.length-1];
}
function musPrato(t,dur,vol){   // prato de condução metálico (6 osciladores quadrados, como bateria eletrônica)
  var c=MUS.ctx,bp=c.createBiquadFilter(),hp=c.createBiquadFilter(),g=c.createGain();
  bp.type="bandpass";bp.frequency.value=9000;bp.Q.value=.7;hp.type="highpass";hp.frequency.value=6500;
  g.gain.setValueAtTime(vol,t);g.gain.exponentialRampToValueAtTime(.0005,t+dur);
  [263,400,421,531,588,824].forEach(function(fq){var o=c.createOscillator();o.type="square";o.frequency.value=fq*1.9;o.connect(bp);o.start(t);o.stop(t+dur+.02)});
  bp.connect(hp);hp.connect(g);musPan(g,.3)}
function musRuido(t,dur,vol,freq,tipo){var c=MUS.ctx,sr=c.createBufferSource(),f=c.createBiquadFilter(),g=c.createGain();
  sr.buffer=MUS.ruido;f.type=tipo||"highpass";f.frequency.value=freq;g.gain.setValueAtTime(vol,t);g.gain.exponentialRampToValueAtTime(.0005,t+dur);
  sr.connect(f);f.connect(g);musPan(g,-.25);sr.start(t,Math.random()*.1);sr.stop(t+dur+.02)}
function musAcorde(T,i){var a=T.acordes[i%T.acordes.length];return {r:T.tom+a[1],iv:TIPOS[a[0]],tipo:a[0]}}
// toca um compasso (8 colcheias) a partir do tempo t
function musCompasso(t){
  var T=TEMAS[MUS.tema],seis=60/T.bpm,i=MUS.passo,A=musAcorde(T,i),B=musAcorde(T,i+1),k;
  function tempo(col){var b=Math.floor(col/2),off=col%2?T.swing:0;return t+(b+off)*seis}
  // baixo: caminhando (swing/blues) ou raiz-quinta (bossa)
  var rb=A.r;while(rb>40)rb-=12;while(rb<28)rb+=12;
  if(T.estilo==="bossa"){musBaixo(tempo(0),rb,seis*1.4,.55);musBaixo(tempo(3),rb+7,seis*.9,.42);musBaixo(tempo(4),rb+7,seis*1.4,.5);musBaixo(tempo(7),rb,seis*.9,.38)}
  else{var nb=B.r;while(nb>40)nb-=12;while(nb<28)nb+=12;
    var v=[rb,rb+A.iv[Math.random()<.5?1:2],rb+(Math.random()<.7?A.iv[2]:A.iv[3]),nb+(Math.random()<.5?1:-1)];
    for(k=0;k<4;k++)musBaixo(tempo(k*2),v[k],seis*.9,.55)}
  // acordes curtos (3ª, 7ª e 9ª) no ritmo do estilo
  var voz=[A.r+A.iv[1],A.r+A.iv[3],A.r+14,A.r+A.iv[2]+12];voz=voz.map(function(m){while(m>68)m-=12;while(m<50)m+=12;return m});
  var golpes=T.estilo==="bossa"?[0,3,5]:T.estilo==="blues"?[1,5]:(Math.random()<.5?[3,6]:[1,4]);
  golpes.forEach(function(c){voz.forEach(function(m,j){musPiano(tempo(c)+j*.008,m,seis*(T.estilo==="bossa"?1.1:.8),.075,j%2?.28:.08)})});
  // bateria: prato de condução, chimbal no 2 e 4, bumbo leve, vassourinha
  if(T.estilo==="bossa"){for(k=0;k<8;k++)musPrato(tempo(k),.05,k%2?.025:.04);[0,3,6].forEach(function(c){musRuido(tempo(c),.05,.12,1800,"bandpass")})}
  else{[0,2,3,4,6,7].forEach(function(c){if(c===3||c===7){if(Math.random()<.85)musPrato(tempo(c),.18,.025)}else musPrato(tempo(c),.45,.04)});
    for(k=0;k<4;k++)musRuido(tempo(k*2),seis*.9,.025,3000,"bandpass");   // vassourinha arrastando
    [2,6].forEach(function(c){musRuido(tempo(c),.03,.1,9000)});musRuido(tempo(0),.12,.18,140,"lowpass");
    if(Math.random()<.5)musRuido(tempo(Math.random()<.5?3:5),.18,.06,2400,"bandpass")}
  // melodia: frases de 2 compassos, depois respira 2 compassos
  MUS.frase=(MUS.frase+1)%4;
  if(MUS.volta===1)musSolo(T,A,tempo,seis);   // solinho de guitarra no 2º giro
  else if(MUS.frase<2){var esc=A.iv.concat([2,5,9]).sort(function(a,b){return a-b}),ult=null;
    for(k=0;k<8;k++){if(Math.random()<(k%2?.45:.3))continue;
      var g=esc[Math.floor(Math.random()*esc.length)],m=A.r+g;while(m<67)m+=12;while(m>81)m-=12;
      if(ult!==null&&Math.abs(m-ult)>7)m+=m>ult?-12:12;ult=m;
      var d=k===7||Math.random()<.25?seis*1.6:seis*.55;musSax(tempo(k),m,d,.075)}}
  MUS.passo++;
  if(MUS.passo%T.acordes.length===0){MUS.volta++;if(MUS.volta>=3){MUS.volta=0;MUS.solo=null;MUS.tema=(MUS.tema+1)%TEMAS.length;MUS.passo=0;MUS.frase=0}}
  return t+4*seis;   // 4 tempos
}
function musLaco(){
  if(!MUS.tocando||!MUS.ctx)return;var c=MUS.ctx;
  if(MUS.prox<c.currentTime+.05)MUS.prox=c.currentTime+.1;
  while(MUS.prox<c.currentTime+.6)MUS.prox=musCompasso(MUS.prox);
}
function musicaToca(){
  if(!MUS.on||mudo||MUS.tocando)return;var c=audio();if(!c)return;
  if(MUS.ctx!==c){MUS.ctx=c;MUS.ondas={};musMonta(c)}
  MUS.tocando=true;MUS.prox=c.currentTime+.15;MUS.ganho.gain.cancelScheduledValues(c.currentTime);MUS.ganho.gain.setValueAtTime(MUS.ganho.gain.value,c.currentTime);MUS.ganho.gain.linearRampToValueAtTime(MUS.vol,c.currentTime+2.5);
  MUS.timer=setInterval(musLaco,120);musLaco();
}
function musicaPara(){
  if(!MUS.tocando)return;MUS.tocando=false;clearInterval(MUS.timer);
  try{var c=MUS.ctx;MUS.ganho.gain.cancelScheduledValues(c.currentTime);MUS.ganho.gain.setValueAtTime(MUS.ganho.gain.value,c.currentTime);MUS.ganho.gain.linearRampToValueAtTime(0,c.currentTime+.4)}catch(e){}
}
function pintaMusica(){var v=$("ini-mus-v");if(v)v.textContent=MUS.on&&!mudo?"ligada":"desligada"}
$("ini-mus").addEventListener("click",function(){MUS.on=!MUS.on;try{localStorage.setItem("matraq-musica",MUS.on?"1":"0")}catch(e){}if(MUS.on){if(mudo){mudo=false;try{localStorage.setItem("general5-mudo","0")}catch(e){}pintaInicio()}musicaToca()}else musicaPara();pintaMusica()});
// Ambiente de bar gerado por código: murmúrio de conversa e risadas (brindes e talheres removidos a pedido, 25/11/2026). Tudo Web Audio.
var BAR={};
function barMonta(c,saida){
  var ent=c.createGain(),lp=c.createBiquadFilter(),conv=c.createConvolver(),seco=c.createGain(),mol=c.createGain();
  lp.type="lowpass";lp.frequency.value=3200;
  var n=Math.floor(c.sampleRate*1.8),b=c.createBuffer(2,n,c.sampleRate);
  for(var ch=0;ch<2;ch++){var d=b.getChannelData(ch);for(var i=0;i<n;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/n,2.5)}
  conv.buffer=b;seco.gain.value=.55;mol.gain.value=.5;
  ent.connect(lp);lp.connect(seco);lp.connect(conv);conv.connect(mol);seco.connect(saida);mol.connect(saida);
  var rb=c.createBuffer(1,c.sampleRate*2,c.sampleRate),rd=rb.getChannelData(0);for(var j=0;j<rd.length;j++)rd[j]=Math.random()*2-1;
  BAR={c:c,ent:ent,ruido:rb};
}
function barPan(no,pan){var c=BAR.c;if(c.createStereoPanner){var p=c.createStereoPanner();p.pan.value=pan;no.connect(p);p.connect(BAR.ent)}else no.connect(BAR.ent)}
var VOGAIS=[[800,1200],[500,1900],[300,2300],[500,900],[350,800],[650,1700]];
// uma pessoa falando: sílabas com vogais trocando, entonação, pausas
function barFala(t0,dur,f0,pan,vol){
  var c=BAR.c,o=c.createOscillator(),ns=c.createBufferSource(),ng=c.createGain(),f1=c.createBiquadFilter(),f2=c.createBiquadFilter(),g=c.createGain(),g1=c.createGain(),g2=c.createGain(),t=t0;
  o.type="sawtooth";ns.buffer=BAR.ruido;ns.loop=true;ng.gain.value=.25;
  f1.type="bandpass";f1.Q.value=6;f2.type="bandpass";f2.Q.value=8;g1.gain.value=1;g2.gain.value=.6;
  o.connect(f1);o.connect(f2);ns.connect(ng);ng.connect(f1);ng.connect(f2);f1.connect(g1);f2.connect(g2);g1.connect(g);g2.connect(g);barPan(g,pan);
  g.gain.setValueAtTime(0,t);o.frequency.setValueAtTime(f0,t);
  while(t<t0+dur){
    var palavra=1+Math.floor(Math.random()*4);
    for(var k=0;k<palavra&&t<t0+dur;k++){
      var sd=.09+Math.random()*.16,v=VOGAIS[Math.floor(Math.random()*VOGAIS.length)],a=vol*(.6+Math.random()*.4);
      f1.frequency.setTargetAtTime(v[0],t,.02);f2.frequency.setTargetAtTime(v[1],t,.02);
      o.frequency.setTargetAtTime(f0*(.85+Math.random()*.35),t,.05);
      g.gain.setTargetAtTime(a,t,.015);g.gain.setTargetAtTime(a*.15,t+sd*.7,.02);t+=sd;
    }
    g.gain.setTargetAtTime(0,t,.03);t+=.08+Math.random()*(Math.random()<.2?.8:.25);
  }
  g.gain.setTargetAtTime(0,t,.05);o.start(t0);ns.start(t0,Math.random());o.stop(t+.3);ns.stop(t+.3);
}
// copo: parciais de sino, curtos
// risada: "ha ha ha" caindo
function barRisada(t,f0,pan,vol){var c=BAR.c,o=c.createOscillator(),f1=c.createBiquadFilter(),f2=c.createBiquadFilter(),g=c.createGain(),ns=c.createBufferSource(),ng=c.createGain(),n=4+Math.floor(Math.random()*4),i,tt=t;
  o.type="sawtooth";f1.type="bandpass";f1.frequency.value=800;f1.Q.value=5;f2.type="bandpass";f2.frequency.value=1250;f2.Q.value=7;ns.buffer=BAR.ruido;ng.gain.value=.5;
  o.connect(f1);o.connect(f2);ns.connect(ng);ng.connect(f1);ng.connect(f2);f1.connect(g);f2.connect(g);barPan(g,pan);g.gain.setValueAtTime(0,t);
  for(i=0;i<n;i++){var a=vol*(1-i/(n+1)),p=f0*(1.25-i*.05);o.frequency.setValueAtTime(p,tt);o.frequency.linearRampToValueAtTime(p*.88,tt+.12);
    g.gain.setTargetAtTime(a,tt,.01);g.gain.setTargetAtTime(0,tt+.09,.025);tt+=.15+Math.random()*.05}
  o.start(t);ns.start(t,Math.random());o.stop(tt+.3);ns.stop(tt+.3)}
// talher no prato
// agenda um trecho [t0, t0+dur)
function barAgenda(t0,dur){
  var vozes=7,i;
  for(i=0;i<vozes;i++){var t=t0+Math.random()*2;while(t<t0+dur){var d=1.5+Math.random()*5;barFala(t,Math.min(d,t0+dur-t),i%2?95+Math.random()*40:175+Math.random()*60,(Math.random()*2-1)*.8,.05+Math.random()*.03);t+=d+Math.random()*2.5}}
  var t=t0+4+Math.random()*5;while(t<t0+dur){barRisada(t,Math.random()<.5?160+Math.random()*40:260+Math.random()*60,(Math.random()*2-1)*.7,.06+Math.random()*.05);t+=7+Math.random()*10}
}

// ambiente do bar (conversa e risadas bem baixinhas), agendado em trechos de 10 s
var AMB={on:true,vol:.46,tocando:false,ctx:null,prox:0,timer:null,ganho:null};
function ambLaco(){if(!AMB.tocando)return;var c=AMB.ctx;if(AMB.prox<c.currentTime+.2)AMB.prox=c.currentTime+.3;while(AMB.prox<c.currentTime+8){barAgenda(AMB.prox,10);AMB.prox+=10}}
function ambToca(){if(!AMB.on||mudo||AMB.tocando)return;var c=audio();if(!c)return;
  if(AMB.ctx!==c){AMB.ctx=c;AMB.ganho=c.createGain();AMB.ganho.gain.value=0;AMB.ganho.connect(c.destination);barMonta(c,AMB.ganho)}
  AMB.tocando=true;AMB.prox=c.currentTime+.3;AMB.ganho.gain.cancelScheduledValues(c.currentTime);AMB.ganho.gain.setValueAtTime(AMB.ganho.gain.value,c.currentTime);AMB.ganho.gain.linearRampToValueAtTime(AMB.vol,c.currentTime+3);
  AMB.timer=setInterval(ambLaco,1500);ambLaco()}
function ambPara(){if(!AMB.tocando)return;AMB.tocando=false;clearInterval(AMB.timer);try{var c=AMB.ctx;AMB.ganho.gain.cancelScheduledValues(c.currentTime);AMB.ganho.gain.setValueAtTime(AMB.ganho.gain.value,c.currentTime);AMB.ganho.gain.linearRampToValueAtTime(0,c.currentTime+.4)}catch(e){}}
function pintaAmb(){var v=$("ini-amb-v");if(v)v.textContent=AMB.on&&!mudo?"ligado":"desligado"}
$("ini-amb").addEventListener("click",function(){AMB.on=!AMB.on;try{localStorage.setItem("matraq-ambiente",AMB.on?"1":"0")}catch(e){}if(AMB.on){if(mudo){mudo=false;try{localStorage.setItem("general5-mudo","0")}catch(e){}pintaInicio();musicaToca()}ambToca()}else ambPara();pintaAmb();pintaMusica()});
