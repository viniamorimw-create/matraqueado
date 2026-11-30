# Gesto/botão "voltar" do celular volta para a tela anterior do jogo em vez de sair do site
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
js=r'''<script>
(function(){
  function $(i){return document.getElementById(i)}
  function vis(e){if(!e||e.hidden)return false;var c=getComputedStyle(e);return c.display!=="none"&&c.visibility!=="hidden"}
  function clica(id){var b=$(id);if(b&&vis(b)&&!b.disabled){b.click();return true}return false}
  function voltar(){
    if($("abertura-hq"))return true;
    if(vis($("mqsenha"))){var f=$("mqsenha").querySelector('[data-x="fecha"]');if(f)f.click();return true}
    if(vis($("mqperfis"))){$("mqperfis").hidden=true;var i=$("inicio");if(i){i.hidden=false;i.classList.add("titulo")}return true}
    if(vis($("tuto"))){if(!clica("tuto-volta"))clica("tuto-pular");return true}
    if(vis($("regras"))){clica("regras-voltar");return true}
    if(vis($("treino"))){clica("tr-voltar");return true}
    if(vis($("balcao"))){clica("bc-voltar");return true}
    if(vis($("perso"))){clica("ps-voltar");return true}
    var x=$("x1");if(vis(x)){try{var b=x.shadowRoot&&x.shadowRoot.getElementById("btn-sair");if(b){b.click();return true}}catch(e){}}
    var i=$("inicio");
    if(vis(i)){if(i.classList.contains("cfg")){clica("ini-voltar");return true}
      if(i.classList.contains("titulo"))return false;   // tela de título: aí sim sai
      i.classList.add("titulo");return true}
    if(vis($("painel"))||vis($("slot")))return true;
    clica("btn-sair");return true;
  }
  try{history.pushState({mq:1},"")}catch(e){}
  addEventListener("popstate",function(){
    if(voltar()){try{history.pushState({mq:1},"")}catch(e){}}
    else{try{history.back()}catch(e){}}
  });
})();
</script>'''
k=s.rindex('</body>');s=s[:k]+js+s[k:]
open(p,'w',encoding='utf-8').write(s);print('ok voltar')
