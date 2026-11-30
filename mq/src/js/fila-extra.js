
(function(){var f=document.getElementById("ps-fila");if(!f)return;
  var g=document.createElement("div");g.className="ps-fila";g.id="ps-fila2";g.setAttribute("aria-hidden","true");
  g.style.pointerEvents="none";for(var i=0;i<5;i++)g.insertAdjacentHTML("beforeend",'<span class="ps-fwrap"><button type="button" class="ps-card trava misterio" tabindex="-1" disabled></button><i class="ps-cad"></i></span>');
  f.parentNode.insertBefore(g,f.nextSibling);
  function ajusta(){var c=f.querySelector(".ps-card");if(!c||!c.offsetHeight)return;
    [].forEach.call(g.querySelectorAll(".ps-card"),function(x){x.style.width="100%";x.style.height=c.offsetHeight+"px"});
    var cs=f.querySelectorAll(".ps-card"),rP=cs.length%5,ws=g.querySelectorAll(".ps-fwrap"),qP=rP?10-cs.length:5;
    [].forEach.call(ws,function(w,i){w.style.display=i<qP?"":"none"});var g0=ws[0];if(rP&&g0){g0.style.gridColumnStart=rP+1;var u=cs[cs.length-1];g.style.setProperty("margin-top","0px","important");
      g.style.setProperty("margin-top",(u.getBoundingClientRect().top-g.getBoundingClientRect().top-3)+"px","important")}}
  new MutationObserver(ajusta).observe(f,{childList:true,subtree:true,attributes:true});addEventListener("resize",ajusta);setInterval(ajusta,800);
})();
