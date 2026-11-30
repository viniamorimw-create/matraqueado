# efeitos sonoros gravados (zip do usuário): tocam no lugar dos sons sintetizados; "Sons do jogo: novos/antigos" nas configurações
import json
P='/home/claude/bozo/Matraqueado.html'
s=open(P,encoding='utf-8').read()
def r1(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
SFX=json.load(open('/home/claude/x1/sfx.json'))
lib=r'''<script>
window.SFX=(function(){
  var DADOS=@DADOS@,ac=null,buf={},ult={},on=true,carregou=false;
  try{on=localStorage.getItem("matraq-sfx")!=="0"}catch(e){}
  function mudo(){try{return localStorage.getItem("general5-mudo")==="1"}catch(e){return false}}
  function ctx(){if(!ac){try{ac=new(window.AudioContext||window.webkitAudioContext)()}catch(e){return null}}if(ac.state==="suspended")ac.resume();return ac}
  function carrega(){if(carregou||!ctx())return;carregou=true;
    Object.keys(DADOS).forEach(function(k){var b64=DADOS[k].split(",")[1],bin=atob(b64),u=new Uint8Array(bin.length);for(var i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);
      ac.decodeAudioData(u.buffer,function(d){buf[k]=d},function(){})})}
  ["pointerdown","keydown"].forEach(function(ev){window.addEventListener(ev,carrega,{once:true,capture:true})});
  function toca(n,vol,gap){
    if(!on)return false;if(mudo())return true;var a=ctx();if(!a)return false;carrega();
    var b=buf[n];if(!b)return false;var t=performance.now();if(gap&&ult[n]&&t-ult[n]<gap)return true;ult[n]=t;
    var src=a.createBufferSource(),g=a.createGain();src.buffer=b;g.gain.value=vol==null?.55:vol;src.connect(g);g.connect(a.destination);src.start();return true}
  return {toca:toca,ligado:function(){return on},liga:function(v){on=v;try{localStorage.setItem("matraq-sfx",v?"1":"0")}catch(e){}}};
})();
</script>'''.replace('@DADOS@',json.dumps(SFX))
i=s.index('</head>');s=s[:i]+lib+'\n'+s[i:]
T='if(window.SFX&&SFX.toca('
r1('function somCopo(){','function somCopo(){if(window.SFX&&SFX.toca("dados_copo",.5,400))return;')
r1('function somPouso(){','function somPouso(){if(window.SFX&&SFX.toca("dados_cair",.5,450))return;')
r1('function somFica(on){','function somFica(on){if(window.SFX&&SFX.toca("dado_segurar",.6))return;')
r1('function somAnota(p){','function somAnota(p){if(window.SFX&&SFX.toca(p>0?"anotar":"riscar",.6))return;')
r1('function somGeneral(){','function somGeneral(){if(window.SFX&&SFX.toca("general",.6))return;')
r1('function somFim(){','function somFim(){if(window.SFX&&SFX.toca("meta_batida",.6))return;')
r1('function somParo(i){','function somParo(i){if(window.SFX&&SFX.toca("caca_niquel_parar",.6))return;')
r1('function somRola(){','function somRola(){if(window.SFX&&SFX.toca("dados_copo",.5,300))return;')
r1('function somTapa(){','function somTapa(){if(window.SFX&&SFX.toca("tapa_mesa",.6,250))return;')
r1('function somAnota(ok){','function somAnota(ok){if(window.SFX&&SFX.toca(ok?"anotar":"riscar",.6))return;')
r1('function somBoom(){','function somBoom(){if(window.SFX&&SFX.toca("garrafa_estouro",.7)){setTimeout(function(){SFX.toca("tampinha_testa",.6)},180);setTimeout(function(){SFX.toca("queda",.6)},700);setTimeout(function(){SFX.toca("levantar",.6)},2900);return}')
r1('function falaJogada(d,boca){','function falaJogada(d,boca){if(window.SFX){if(X1.pontos(9,d,boca))SFX.toca("general",.6);else if(X1.pontos(8,d,boca)||X1.pontos(7,d,boca)||X1.pontos(6,d,boca))SFX.toca("jogada_boa",.55)}')
r1('function fim(vence,bomba){','function fim(vence,bomba){if(window.SFX)SFX.toca(vence==="eu"?"vitoria_duelo":"derrota_duelo",.6);')
r1('function ganhaFichas(n,motivo){','function ganhaFichas(n,motivo){if(n&&window.SFX)SFX.toca("fichas",.55,300);')
r1('function faixa(txt,sub,cls){','function faixa(txt,sub,cls){if(window.SFX&&cls==="m")SFX.toca("maldicao",.6);')
r1('function giraSlot(){','function giraSlot(){if(window.SFX){SFX.toca("caca_niquel_alavanca",.6);setTimeout(function(){SFX.toca("caca_niquel_rolos",.4)},250)}')
r1('function introInicia(){','function introInicia(){if(window.SFX)SFX.toca("chefe_chegada",.6);')
r1('function aplicaBonus(b){','function aplicaBonus(b){if(window.SFX)SFX.toca("bencao",.55,400);')
r1('function abrePainel(titulo,linhas,botoes,grade){','function abrePainel(titulo,linhas,botoes,grade){if(window.SFX)SFX.toca("painel_abrir",.4,200);')
# garrafa girando: som próprio
r1('GAR.ini=GAR.ang;GAR.fim=GAR.ang+dd+2*Math.PI*2;GAR.t0=now;GAR.dur=2600;GAR.lado=perde;somTapa()}','GAR.ini=GAR.ang;GAR.fim=GAR.ang+dd+2*Math.PI*2;GAR.t0=now;GAR.dur=2600;GAR.lado=perde;if(!(window.SFX&&SFX.toca("garrafa_girar",.55)))somTapa()}')
# botão de configuração
css='''#ini-sfx{}'''
r1('<button class="opc px cf" id="ini-amb" type="button"><span>Ambiente</span><b id="ini-amb-v">ligado</b></button>','<button class="opc px cf" id="ini-amb" type="button"><span>Ambiente</span><b id="ini-amb-v">ligado</b></button>\n    <button class="opc px cf" id="ini-sfx" type="button"><span>Sons do jogo</span><b id="ini-sfx-v">novos</b></button>')
js='''<script>(function(){var b=document.getElementById("ini-sfx"),v=document.getElementById("ini-sfx-v");if(!b)return;function p(){v.textContent=SFX.ligado()?"novos":"antigos"}p();b.addEventListener("click",function(){SFX.liga(!SFX.ligado());p();SFX.toca("botao",.6)})})();</script>'''
i=s.rindex('</body>');s=s[:i]+js+s[i:]
open(P,'w',encoding='utf-8').write(s);print('ok')
