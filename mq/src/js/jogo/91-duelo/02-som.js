

/* ---------- som (usa o áudio do jogo, então respeita o botão Som) ---------- */
function audio(){return audioDoJogo()}
function bip(f,d,v,tipo,quando){var a=audio();if(!a)return;var o=a.createOscillator(),g=a.createGain(),t=a.currentTime+(quando||0);o.type=tipo||"square";o.frequency.setValueAtTime(f,t);g.gain.setValueAtTime(v||.05,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g);g.connect(a.destination);o.start(t);o.stop(t+d+.02)}
function ruido(d,v){var a=audio();if(!a)return;var n=Math.floor(a.sampleRate*d),b=a.createBuffer(1,n,a.sampleRate),x=b.getChannelData(0),i;for(i=0;i<n;i++)x[i]=(Math.random()*2-1)*Math.pow(1-i/n,2);var s=a.createBufferSource(),g=a.createGain();s.buffer=b;g.gain.value=v;s.connect(g);g.connect(a.destination);s.start()}
function somRola(){for(var i=0;i<5;i++)bip(300+Math.random()*500,.03,.03,"square",i*.07)}
var tapaT=0;
function somTapa(){var t=performance.now();if(t-tapaT<400)return;tapaT=t;ruido(.12,.5);bip(90,.12,.2,"sine")}   // não toca dois tapas juntos
function somAnota(ok){if(ok){bip(520,.07,.05);bip(780,.1,.05,"square",.07)}else bip(160,.15,.06,"sawtooth")}
function somBoom(){ruido(1.1,.9);bip(60,.8,.4,"sine")}
function somTique(){bip(1400,.02,.03)}
