# seleção de personagem: mais uma fileira de personagens bloqueados (sem informação)
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
css='#ps-fila2{margin-top:-4px!important}\n#ps-fila2 .ps-card.misterio{background:#120608!important;cursor:default!important;filter:none!important}\n#ps-fila2 .ps-fwrap{pointer-events:none}\n'
i=s.index('</style>');s=s[:i]+css+s[i:]
js='''<script>
(function(){var f=document.getElementById("ps-fila");if(!f)return;
  var g=document.createElement("div");g.className="ps-fila";g.id="ps-fila2";g.setAttribute("aria-hidden","true");
  for(var i=0;i<5;i++)g.insertAdjacentHTML("beforeend",'<span class="ps-fwrap"><button type="button" class="ps-card trava misterio" tabindex="-1" disabled></button><i class="ps-cad"></i></span>');
  f.parentNode.insertBefore(g,f.nextSibling);
  function ajusta(){var c=f.querySelector(".ps-card");if(!c||!c.offsetHeight)return;
    [].forEach.call(g.querySelectorAll(".ps-card"),function(x){x.style.width="100%";x.style.height=c.offsetHeight+"px"})}
  new MutationObserver(ajusta).observe(f,{childList:true,subtree:true,attributes:true});addEventListener("resize",ajusta);setInterval(ajusta,800);
})();
</script>'''
k=s.rindex('</body>');s=s[:k]+js+s[k:]
open(p,'w',encoding='utf-8').write(s);print('ok ps mais')
