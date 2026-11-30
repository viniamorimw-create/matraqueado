/* ---------- som ---------- */
var AC=null,mudo=false,chiado=null;
try{mudo=localStorage.getItem("general5-mudo")==="1"}catch(e){}
function audio(){
  if(mudo)return null;
  try{
    if(!AC){var K=window.AudioContext||window.webkitAudioContext;if(!K)return null;AC=new K()}
    if(AC.state==="suspended")AC.resume();
    return AC;
  }catch(e){return null}
}
function clac(a,t,freq,vol,dur){
  try{
    if(!chiado){chiado=a.createBuffer(1,a.sampleRate*.2,a.sampleRate);var d=chiado.getChannelData(0);for(var i=0;i<d.length;i++)d[i]=Math.random()*2-1}
    var s=a.createBufferSource(),f=a.createBiquadFilter(),g=a.createGain();
    s.buffer=chiado;f.type="bandpass";f.frequency.value=freq;f.Q.value=1.2;
    g.gain.setValueAtTime(vol,t);g.gain.exponentialRampToValueAtTime(.001,t+dur);
    s.connect(f);f.connect(g);g.connect(a.destination);s.start(t);s.stop(t+dur);
  }catch(e){}
}
function nota(a,t,freq,dur,vol){
  try{
    var o=a.createOscillator(),g=a.createGain();
    o.type="square";o.frequency.value=freq;
    g.gain.setValueAtTime(vol,t);g.gain.exponentialRampToValueAtTime(.001,t+dur);
    o.connect(g);g.connect(a.destination);o.start(t);o.stop(t+dur);
  }catch(e){}
}
function toca(freqs,passo,dur){var a=audio();if(!a)return;var t=a.currentTime+.01;freqs.forEach(function(f,i){nota(a,t+i*passo,f,dur,.07)})}
function somPouso(){var a=audio();if(!a)return;var t=a.currentTime+.01;clac(a,t,800+Math.random()*700,.4,.07);clac(a,t+.05,1300,.22,.05)}
function somEntra(){var a=audio();if(!a)return;clac(a,a.currentTime+.01,600+Math.random()*500,.16,.04)}
function somCopo(){
  var a=audio();if(!a)return;var t=a.currentTime+.01;
  for(var i=0;i<9;i++)clac(a,t+i*.05+Math.random()*.015,600+Math.random()*1100,.3,.05);
}
function somFica(on){toca([on?740:494],0,.06)}
function somAnota(p){toca(p>0?[523,784]:[220,165],.09,.12)}
function somGeneral(){toca([523,659,784,1047,784,1047],.1,.16)}
function somFim(){toca([392,523,659,784,659,784,1047],.13,.2)}

