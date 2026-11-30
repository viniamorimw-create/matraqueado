# fim da partida clássica: cartão com nome e pontuação por cima da cena, cartela visível (pra print)
import json,base64,io
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
A=json.load(open('/home/claude/x1/ui2_arte.json'));O=json.load(open('/home/claude/x1/mesa_arte.json'))
def nine(k,bw):return 'border-style:solid;border-width:%s;border-image:url(%s) %d fill/%s stretch'%(bw,A[k]['src'],A[k]['s'],bw)
css='''
#placar{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%) scale(.9);width:min(92vw,400px);z-index:800;
  @CART;padding:2px 10px 8px;text-align:center;color:#2a1208;opacity:0;transition:opacity .35s,transform .45s cubic-bezier(.3,1.5,.5,1);pointer-events:none}
#placar.on{opacity:1;transform:translate(-50%,-50%) scale(1);pointer-events:auto}
#placar *{font-family:"PixB","JerseyG",sans-serif!important;font-weight:400!important}
#placar .pl-logo{height:50px;margin:8px auto 0;background:url(@LOGO) center/contain no-repeat}
#placar .pl-modo{font-size:14px;letter-spacing:3px;color:#7a4a28}
#placar .pl-nome{font-size:26px;line-height:1;color:#8a1420;margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#placar .pl-pts{font-size:64px;line-height:.9;color:#2a1208;margin:2px 0 0;text-shadow:3px 3px 0 #e8c98a}
#placar .pl-pts small{font-size:22px;color:#7a4a28;margin-left:4px}
#placar .pl-rec{font-size:16px;color:#7a4a28;margin-top:2px}
#placar .pl-rec.novo{color:#fff2d6;background:#8a1420;display:inline-block;padding:2px 10px;border-radius:3px;animation:plPisca 1s steps(2) infinite}
@keyframes plPisca{50%{opacity:.55}}
#placar .pl-data{font-size:13px;color:#9a7a58;margin-top:3px}
#placar .pl-bts{display:flex;gap:8px;justify-content:center;margin-top:6px}
#placar .pl-bts button{font-size:16px;padding:5px 14px;color:#fff2d6;background:#3a0c10;border:2px solid #c9952e;border-radius:4px;cursor:pointer}
#placar .pl-nomeform{display:flex;gap:6px;justify-content:center;margin:4px 0 2px}
#placar .pl-nomeform input{width:60%;font-size:20px;padding:4px 8px;border:2px solid #c9952e;background:#fff8e6;color:#2a1208;border-radius:3px;text-align:center}
#placar .pl-nomeform button{font-size:16px;padding:4px 12px;color:#fff2d6;background:#8a1420;border:2px solid #c9952e;border-radius:3px}
#placar .pl-x{position:absolute;right:6px;top:2px;background:none;border:0;color:#7a4a28;font-size:20px;cursor:pointer}
'''.replace('@CART',nine('cartela','14px 16px')).replace('@LOGO',O['titulo_sf']['src'])
i=s.index('</style>');s=s[:i]+css+s[i:]
s=s.replace('</body>','<div id="placar" role="dialog" aria-label="Resultado"></div>\n</body>',1) if False else s
import re as _r;m=_r.search(r'<body[^>]*>',s);s=s[:m.end()]+'\n<div id="placar" role="dialog" aria-label="Resultado"></div>'+s[m.end():]
a='    if(!R)setTimeout(somFim,700);\n'
assert s.count(a)==1
s=s.replace(a,a+'    if(!R&&S.jogadores===1)setTimeout(mostraPlacar,1400);\n')
js=r'''
/* cartão do resultado (clássico, 1 jogador) — feito para print */
function mostraPlacar(){
  if(!S||!S.fim||R)return;
  var pts=total(S.scores[0]),rec=lerRecorde(),novo=pts>0&&pts>=rec,d=new Date();
  var dt=("0"+d.getDate()).slice(-2)+"/"+("0"+(d.getMonth()+1)).slice(-2)+"/"+d.getFullYear();
  var el=$("placar");
  var temNome=!!(S.nomes&&S.nomes[0]);
  el.innerHTML='<button type="button" class="pl-x" aria-label="Fechar">✕</button><div class="pl-modo">MODO CLÁSSICO</div>'+
    (temNome?'<div class="pl-nome">'+esc(nomeJog(0))+'</div>':'<form class="pl-nomeform"><input id="pl-nome-in" maxlength="12" placeholder="Seu nome" autocomplete="off"><button type="submit">OK</button></form>')+
    '<div class="pl-pts">'+pts+'<small>pts</small></div>'+
    (novo?'<div class="pl-rec novo">NOVO RECORDE!</div>':'<div class="pl-rec">Recorde: '+rec+'</div>')+
    '<div class="pl-data">'+dt+'</div>'+
    '<div class="pl-bts"><button type="button" class="pl-nova">Jogar de novo</button></div><div class="pl-logo"></div>';
  el.classList.add("on");
}
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
$("placar").addEventListener("submit",function(e){
  e.preventDefault();var v=$("pl-nome-in").value.trim().slice(0,12);if(!v)return;
  try{var n=lerNomes();n[0]=v;localStorage.setItem("general5-nomes",JSON.stringify(n))}catch(x){}
  $("ini-nome1").value=v;if(S){S.nomes=S.nomes||[];S.nomes[0]=v}desenha();mostraPlacar();
});
$("placar").addEventListener("click",function(e){
  if(e.target.closest(".pl-x")){this.classList.remove("on");return}
  if(e.target.closest(".pl-nova")){this.classList.remove("on");$("ini-comecar").click()}
});
document.addEventListener("click",function(e){var pl=$("placar");if(pl.classList.contains("on")&&!e.target.closest("#placar")&&S&&!S.fim)pl.classList.remove("on")},true);
'''
k=s.index('function textoFim(){');s=s[:k]+js+s[k:]
open(p,'w',encoding='utf-8').write(s);print('ok placar')
