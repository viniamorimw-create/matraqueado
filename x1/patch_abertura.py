# abertura (cutscene curta) antes da primeira Noitada: briga na rua, fuga, porta do KAT4 House, salão
import base64,io
from PIL import Image
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
def uri(path,w=None,fmt='WEBP'):
    im=Image.open(path).convert('RGB')
    if w:im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    b=io.BytesIO();im.save(b,fmt,quality=88);return 'data:image/%s;base64,'%fmt.lower()+base64.b64encode(b.getvalue()).decode()
FAC=uri('/home/claude/arte/abertura/fachada.png',540)
SAL=uri('/home/claude/site/assets/cenario/salao.png',None,'PNG')
css='''
#abertura{position:fixed;inset:0;z-index:9000;background:#07020a;overflow:hidden;font-family:var(--f-display,inherit);color:#f6e7c8;touch-action:manipulation;user-select:none}
#abertura[hidden]{display:none}
#abertura .ab-img{position:absolute;inset:0;background:center/cover no-repeat;image-rendering:pixelated;opacity:0;transition:opacity .9s}
#abertura .ab-img.on{opacity:1}
#abertura .ab-fac{background-image:url(@FAC);background-position:50% 30%}
#abertura .ab-fac.on{animation:abZoom 7s ease-in forwards}
@keyframes abZoom{from{transform:scale(1.02)}to{transform:scale(1.9) translate(10%,-14%)}}
#abertura .ab-sal{background-image:url(@SAL);background-size:auto 100%}
#abertura .ab-sal.on{animation:abPan 9s linear forwards}
@keyframes abPan{from{background-position:0% 50%}to{background-position:100% 50%}}
#abertura .ab-rua{background:radial-gradient(ellipse at 50% 60%,#2a0d14 0%,#07020a 70%)}
#abertura .ab-rua.on::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(100deg,rgba(255,255,255,.05) 0 1px,transparent 1px 9px);animation:abChuva .35s linear infinite}
@keyframes abChuva{to{background-position:-18px 60px}}
#abertura.treme{animation:abTreme .35s steps(3) 3}
@keyframes abTreme{0%,100%{transform:none}33%{transform:translate(-6px,3px)}66%{transform:translate(5px,-4px)}}
#abertura .ab-flash{position:absolute;inset:0;background:#ffcf7a;opacity:0;pointer-events:none}
#abertura .ab-flash.on{animation:abFlash 1s ease-out}
@keyframes abFlash{0%{opacity:0}25%{opacity:.95}100%{opacity:0}}
#abertura .ab-vin{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,transparent 45%,rgba(0,0,0,.75) 100%);pointer-events:none}
#abertura .ab-txt{position:absolute;left:6%;right:6%;bottom:9%;padding:14px 16px;background:rgba(10,3,8,.78);border:3px solid #c9952e;box-shadow:0 0 0 2px #2a0a0a,0 6px 18px rgba(0,0,0,.6);
  font-size:clamp(17px,4.8vw,22px);line-height:1.35;min-height:3.2em;letter-spacing:.5px;text-shadow:2px 2px 0 #000}
#abertura .ab-txt b{color:#ffcf4a;font-weight:400}
#abertura .ab-cap{position:absolute;top:7%;left:0;right:0;text-align:center;font-size:clamp(28px,9vw,44px);color:#ffcf4a;text-shadow:3px 3px 0 #000;opacity:0;transition:opacity .8s}
#abertura .ab-cap.on{opacity:1}
#abertura .ab-cap small{display:block;font-size:.42em;color:#f6e7c8;letter-spacing:3px;margin-top:4px}
#abertura .ab-pular{position:absolute;top:max(12px,env(safe-area-inset-top));right:12px;padding:6px 12px;font:inherit;font-size:15px;color:#f6e7c8;background:rgba(0,0,0,.55);border:2px solid #c9952e;border-radius:4px}
#abertura .ab-toque{position:absolute;bottom:3%;left:0;right:0;text-align:center;font-size:13px;color:#c9b38a;opacity:.8;animation:abPisca 1.2s steps(2) infinite}
@keyframes abPisca{50%{opacity:.2}}
'''.replace('@FAC',FAC).replace('@SAL',SAL)
html='''<div id="abertura" hidden>
<div class="ab-img ab-rua"></div><div class="ab-img ab-fac"></div><div class="ab-img ab-sal"></div>
<div class="ab-vin"></div><div class="ab-flash"></div>
<div class="ab-cap">KAT4 House<small>O PRIMEIRO CONTATO</small></div>
<div class="ab-txt"></div><button class="ab-pular" type="button">Pular ▸</button><div class="ab-toque">toque para continuar</div></div>
'''
js=r'''<script>
/* abertura: cutscene curta antes da primeira Noitada (toque avança, "Pular" encerra) */
(function(){
  var K="matraq-abertura-v1";
  var CENAS=[
    {img:"rua",treme:1,txt:"Uma briga de rua. Gente demais contra um só."},
    {img:"rua",treme:1,txt:"Sem chance de vencer, só restava uma coisa: <b>correr</b>."},
    {img:"fac",txt:"Entre as ruas escuras, uma porta iluminada. Sem pensar duas vezes, você entra."},
    {img:"sal",flash:1,txt:"Lá dentro, outro mundo. Dados rolando, copos tilintando, garrafas estourando."},
    {img:"sal",txt:"Jogadores experientes, empresários, figuras de todo tipo. Aqui, <b>reputações se fazem na mesa</b>."},
    {img:"fac",cap:1,txt:"Você queria só fugir. Mas esta noite pode mudar o rumo da sua história."}
  ];
  var el,i,timer,tw,fim;
  function mostra(){
    var c=CENAS[i];clearTimeout(timer);clearInterval(tw);
    ["rua","fac","sal"].forEach(function(k){var d=el.querySelector(".ab-"+k);var on=c.img===k;if(on&&!d.classList.contains("on")){d.classList.remove("on");void d.offsetWidth}d.classList.toggle("on",on)});
    el.querySelector(".ab-cap").classList.toggle("on",!!c.cap);
    if(c.treme){el.classList.remove("treme");void el.offsetWidth;el.classList.add("treme")}
    if(c.flash){var f=el.querySelector(".ab-flash");f.classList.remove("on");void f.offsetWidth;f.classList.add("on")}
    var t=el.querySelector(".ab-txt"),alvo=c.txt,n=0,plano=alvo.replace(/<[^>]+>/g,"");
    t.innerHTML="";tw=setInterval(function(){n++;if(n>=plano.length){clearInterval(tw);t.innerHTML=alvo;return}t.textContent=plano.slice(0,n)},28);
    timer=setTimeout(prox,Math.max(3200,plano.length*55+1400));
  }
  function prox(){
    var t=el.querySelector(".ab-txt");
    if(tw&&t.textContent.length<CENAS[i].txt.replace(/<[^>]+>/g,"").length){clearInterval(tw);t.innerHTML=CENAS[i].txt;clearTimeout(timer);timer=setTimeout(prox,2600);return}
    i++;if(i>=CENAS.length)return acaba();mostra();
  }
  function acaba(){clearTimeout(timer);clearInterval(tw);el.hidden=true;try{localStorage.setItem(K,"1")}catch(e){}var f=fim;fim=null;if(f)f()}
  window.MQAbertura=function(cb){el=document.getElementById("abertura");if(!el){cb&&cb();return}fim=cb;i=0;el.hidden=false;mostra()};
  document.addEventListener("DOMContentLoaded",function(){
    el=document.getElementById("abertura");if(!el)return;
    el.addEventListener("click",function(e){if(e.target.closest(".ab-pular"))return acaba();prox()});
    var b=document.getElementById("ini-survival");
    if(b)b.addEventListener("click",function(e){
      var visto;try{visto=localStorage.getItem(K)}catch(x){visto=1}
      if(visto)return;e.stopImmediatePropagation();e.preventDefault();
      MQAbertura(function(){b.click()});
    },true);
    var tst=document.getElementById("tst");
    if(tst){var bt=document.createElement("button");bt.type="button";bt.textContent="Ver abertura";bt.onclick=function(){tst.hidden=true;MQAbertura()};var alvo=tst.querySelector("section,div")||tst;alvo.appendChild(bt)}
  });
})();
</script>'''
i=s.index('</style>');s=s[:i]+css+s[i:]
k=s.rindex('</body>');s=s[:k]+html+js+s[k:]
open(p,'w',encoding='utf-8').write(s);print('ok abertura')
