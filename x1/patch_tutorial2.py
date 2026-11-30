# tutorial refeito: só o modo clássico, visual igual ao da mesa (molduras, dados, cartela, botões)
import json,base64,io
import numpy as np
from PIL import Image
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
A=json.load(open('/home/claude/x1/ui2_arte.json'))
def esc(k,f):
    im=Image.open(io.BytesIO(base64.b64decode(A[k]['src'].split(',',1)[1]))).convert('RGBA');a=np.array(im).astype(float)
    r,g,b=a[...,0],a[...,1],a[...,2];ouro=(r>140)&(g>90)&(b<120)&(r-b>70)
    for c in range(3):a[...,c]=np.where(ouro,a[...,c],a[...,c]*f)
    o=io.BytesIO();Image.fromarray(a.clip(0,255).astype('uint8'),'RGBA').save(o,'PNG');return 'url(data:image/png;base64,'+base64.b64encode(o.getvalue()).decode()+')'
def nine(k,bw,f=1):return 'border-style:solid!important;border-width:%s!important;border-image:%s %d fill/%s stretch!important;background:none!important;box-shadow:none!important'%(bw,esc(k,f) if f!=1 else 'url('+A[k]['src']+')',A[k]['s'],bw)
css='''
/* ===== tutorial (clássico) no visual da mesa ===== */
#tuto{background:rgba(10,3,5,.82)!important}
#tuto .tuto-card{@CART;max-width:390px!important;padding:6px 8px 10px!important;color:#2a1208!important;gap:8px!important}
#tuto .tuto-card *{font-family:"PixB","JerseyG",sans-serif!important;font-weight:400!important}
#tuto .tuto-topo{font-size:15px!important;color:#7a4a28!important;letter-spacing:1px}
#tuto .tuto-pular{color:#7a1420!important;font-size:16px!important}
#tuto h2{font-size:32px!important;line-height:1!important;color:#8a1420!important;text-shadow:none!important;margin:0!important}
html body #tuto #tuto-corpo p{font-size:19px!important;line-height:1.22!important;margin:6px 0!important;color:#2a1208!important}
#tuto .tuto-corpo b{color:#8a1420!important}
/* feltro vinho com os dados, igual à mesa */
#tuto .tm-feltro{@PAINEL;padding:4px 2px!important;margin:4px 0!important}
#tuto .tm-feltro .tuto-mesa{background:none!important;border:0!important;box-shadow:none!important;padding:2px 0!important;margin:0!important}
#tuto .tm-feltro .etiquetas{color:#ff6a70!important;font-size:16px!important;height:16px!important;margin:2px auto 0!important;text-shadow:2px 2px 0 #000!important}
#tuto .tm-acao{display:grid;grid-template-columns:1fr auto;gap:8px;align-items:center;margin:6px 0 2px}
#tuto .tm-rolar{@ROLAR;font-size:26px!important;color:#fff2d6!important;text-shadow:2px 2px 0 #4a0606!important;min-height:46px;letter-spacing:2px}
#tuto .tm-tent{@CAIXA;min-width:80px;text-align:center;color:#fff2d6!important;line-height:1}
#tuto .tm-tent small{display:block;font-size:12px!important;color:#e8d3a8!important}
#tuto .tm-tent b{font-size:24px!important;color:#fff2d6!important}
#tuto .tm-reset{display:block;margin:6px auto 0;padding:4px 14px;font-size:17px!important;color:#7a1420!important;background:#f3e2bd;border:2px solid #c9952e;border-radius:4px;cursor:pointer}
html body #tuto #tuto-corpo .tuto-msg{font-size:18px!important;color:#7a1420!important;min-height:2.4em;margin:4px 0 0!important}
/* cartela igual à da mesa */
#tuto .tm-cart{display:grid;grid-template-columns:repeat(3,1fr);border:3px solid #3a1a0c;background:#fbf0d6;margin:4px 0}
html body #tuto .tm-cart span{border-right:2px solid #3a1a0c;border-bottom:2px solid #3a1a0c;padding:4px 2px 3px;text-align:center;font-size:15px;color:#3a1a0c;letter-spacing:.5px;text-transform:uppercase;line-height:1}
#tuto .tm-cart span:nth-child(3n){border-right:0}
#tuto .tm-cart span.gen{grid-column:1/-1;border-right:0;border-bottom:0}
#tuto .tm-cart span b{display:block;font-size:20px;color:#8a1420;min-height:20px;margin-top:2px}
#tuto .tm-cart span.alvo{background:#ffe08a;box-shadow:inset 0 0 0 2px #c9952e}
#tuto .tm-cart span.risc b{color:#5a3a2a;text-decoration:line-through}
/* lista de jogadas */
#tuto .tm-lista{display:flex;flex-direction:column;gap:5px;margin:4px 0}
#tuto .tm-linha{display:grid;grid-template-columns:auto 1fr auto;gap:8px;align-items:center;padding:4px 8px;background:#3a0c10;border:2px solid #c9952e;border-radius:3px}
#tuto .tm-linha .tuto-mini{background:none!important;padding:0!important}
#tuto .tm-linha strong{color:#fff2d6!important;font-size:18px;line-height:1}
#tuto .tm-linha strong small{display:block;color:#e8c98a;font-size:13px}
#tuto .tm-linha em{font-style:normal;color:#ffcf4a;font-size:24px}
/* navegação com os botões do jogo */
#tuto .tuto-nav{gap:8px!important}
#tuto #tuto-prox{@ROLAR;font-size:26px!important;color:#fff2d6!important;text-shadow:2px 2px 0 #4a0606!important;min-height:48px!important}
#tuto #tuto-volta{@BTN;color:#fff2d6!important;font-size:18px!important;min-height:48px!important}
#tuto .tuto-pontos i{background:#d8b98a!important}
#tuto .tuto-pontos i.on{background:#8a1420!important}
'''
for k,v in {'@CART':nine('cartela','16px 18px'),'@PAINEL':nine('painel','14px',.78),'@ROLAR':nine('rolar','16px 18px',.72),'@CAIXA':nine('caixa','9px',.72),'@BTN':nine('btn','10px',.72)}.items():css=css.replace(k,v)
i=s.index('</style>');s=s[:i]+css+s[i:]
js=r'''
/* tutorial (clássico) — passos novos */
(function(){
  function feltro(ds,g,pode){return '<div class="tm-feltro">'+tutoMesa(ds,g,pode)+'</div>'}
  var ORD=[["Ás"],["Full"],["Quadra"],["Duque"],["Seguida"],["Quina"],["Terno"],["Quadrada"],["Sena"],["General"]];
  function cart(v,alvo,risc){return '<div class="tm-cart" aria-hidden="true">'+ORD.map(function(n,i){var k=n[0],x=v[k]||"";
    return '<span class="'+(i===9?"gen ":"")+(k===alvo?"alvo ":"")+(k===risc?"risc":"")+'">'+k+'<b>'+x+'</b></span>'}).join("")+'</div>'}
  tutoDemoPinta=function(){
    var D=tutoDemo,resta=3-D.lance,msg;
    if(D.lance===1&&!D.g.some(Boolean))msg="Toque nos três 6 para manter e jogue o resto.";
    else msg=tutoJogada(D.d)+(resta?"":" Fim das tentativas: hora de anotar.");
    $("tuto-demo").innerHTML=feltro(D.d,D.g,resta>0)+
      '<div class="tm-acao"><button type="button" class="tm-rolar" id="tuto-rola">'+(resta?"JOGAR":"DE NOVO")+'</button>'+
      '<div class="tm-tent"><small>Tentativas</small><b>'+resta+'</b></div></div>'+
      '<p class="tuto-msg" aria-live="polite">'+msg+'</p>';
  };
  TUTO=[
    {t:"Bem-vindo ao Matraqueado",h:function(){return feltro([5,5,5,2,2])+
      '<p>O Matraqueado tem 5 dados, uma cartela com 10 casas e 10 rodadas.</p>'+
      '<p>A cada rodada você monta uma jogada e anota numa casa. No fim, ganha quem somou mais.</p>'}},
    {t:"Jogue até 3 vezes",h:function(){return '<p>Toque em <b>JOGAR</b>. Depois toque nos dados que quer manter: aparece <b>FICA</b> e eles não rolam mais.</p><p><b>Experimente:</b></p><div id="tuto-demo"></div>'},
     depois:function(){tutoDemoNovo();tutoDemoPinta()}},
    {t:"Anote na cartela",h:function(){return feltro([6,6,6,2,4])+cart({Sena:"18"},"Sena")+
      '<p>No fim da rodada, toque numa casa livre. De <b>Ás a Sena</b>, soma os dados daquele número: três 6 na Sena valem <b>18</b>.</p>'}},
    {t:"Jogadas especiais",h:function(){
      var L=[[[3,3,3,5,5],"Full","3 iguais + 2 iguais","15"],[[2,3,4,5,6],"Seguida","1 a 5 ou 2 a 6","20"],[[4,4,4,4,1],"Quadrada","4 iguais","25"],[[1,1,1,1,1],"General","5 iguais","50"]];
      return '<div class="tm-lista">'+L.map(function(x){return '<div class="tm-linha">'+tutoMini(x[0])+'<strong>'+x[1]+'<small>'+x[2]+'</small></strong><em>'+x[3]+'</em></div>'}).join("")+'</div>'+
      '<p>Essas valem pontos fixos, não importa a soma.</p>'}},
    {t:"De boca vale mais",h:function(){return feltro([2,3,4,5,6])+
      '<p>Se a jogada especial sair com os <b>5 dados jogados juntos</b> (sem nenhum FICA), ganha <b>+5</b>.</p>'+
      '<p>E o <b>General de boca</b> vale <b>100</b>!</p>'}},
    {t:"Uma casa por rodada",h:function(){return cart({"Ás":"3",Duque:"6",Sena:"18",Full:"15",Quadrada:"25",Quina:"0"},null,"Quina")+
      '<p>Cada casa só pode ser usada <b>uma vez</b>. Se nada servir, <b>risque</b> uma casa: ela fica com zero.</p>'+
      '<p>Dica: riscar o General costuma doer menos que gastar a Sena com pouco.</p>'}},
    {t:"Pronto!",h:function(){return feltro([6,6,6,6,6])+
      '<p>Agora é com você. Vamos para a mesa no <b>Modo Clássico</b>.</p>'+
      '<p>Para rever, toque em <b>Tutorial</b> na tela inicial.</p>'}}
  ];
  // no último passo, JOGAR já abre o modo clássico
  $("tuto-corpo").addEventListener("click",function(e){if(e.target.closest("#tuto-reset")){e.stopPropagation();tutoDemoNovo();tutoDemoPinta()}},true);
  $("tuto-prox").addEventListener("click",function(){if(tutoPasso>=TUTO.length-1)setTimeout(function(){var c=$("ini-comecar");if(c&&$("tuto").hidden)c.click()},60)},true);
})();
'''
k=s.index('function tutoPinta(){');assert s.count('function tutoPinta(){')==1;s=s[:k]+js+s[k:]
open(p,'w',encoding='utf-8').write(s);print('ok tutorial2')
