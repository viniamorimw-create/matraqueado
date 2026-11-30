


/* ---------- quem começa: dado mais alto ---------- */
async function quemComeca(){
  var f=ficha;
  for(;;){   // espera o adversário sentar (e a abertura do chefe acabar)
    var ch=CENA.chega,C=CHG[CFG.look];
    if(!INTRO&&!(ch&&C&&CENA.t-ch.t0<3.3))break;
    await espera(150);if(f!==ficha)return;if(f!==ficha)return;
  }
  await espera(350);if(f!==ficha)return;if(f!==ficha)return;
  var nm=nomeR(),v1=0,v2=0,tela=$("tela"),cx=$("cx");
  function pinta(a,b,rolA,rolB,msg,bt,gan){
    var fim=gan?'<span class="qm-faixa">'+msg+'</span>':msg||"";
    cx.innerHTML='<h2 class="qm-tit">QUEM<br>COMEÇA?</h2>'+
      '<div class="qm"><div><span>'+nm+'</span>'+(a?htmlDado(a,0,false,rolA,false,gan==="ele"?" ganha":""):'<i class="qm-vazio"></i>')+'</div>'+
      '<div><span>Você</span>'+(b?htmlDado(b,1,false,rolB,false,gan==="eu"?" ganha":""):'<i class="qm-vazio"></i>')+'</div></div>'+
      '<div class="qm-div">★</div><div class="qm-msg">'+fim+'</div>'+(bt?'<button type="button" id="qm-rolar"'+(bt==="esp"?' disabled':'')+'>'+(bt==="esp"?"AGUARDE":"ROLAR")+'</button>':'');
  }
  async function rola(quem){   // anima o dado e devolve o valor
    var v=0;somRola();
    for(var k=0;k<9;k++){v=sorteia();if(quem==="ele")pinta(v,v2,true,false,"","esp");else pinta(v1,v,false,true,"","esp");await espera(70+k*12);if(f!==ficha)return 0}
    somTique();return v;
  }
  tela.classList.add("quem");tela.hidden=false;
  for(;;){
    v1=0;v2=0;pinta(0,0,false,false,nm+" rola primeiro...","esp");
    await espera(700);if(f!==ficha)return;if(f!==ficha)return;
    v1=await rola("ele");if(f!==ficha)return;
    pinta(v1,0,false,false,nm+" tirou "+v1+".","rolar");
    await new Promise(function(ok){$("qm-rolar").onclick=ok});if(f!==ficha)return;
    v2=await rola("eu");if(f!==ficha)return;
    if(v1!==v2)break;
    pinta(v1,v2,false,false,"Empate! De novo.",null);
    await espera(1300);if(f!==ficha)return;if(f!==ficha)return;
  }
  var eu=v2>v1;J.primeiro=eu?"eu":"ele";
  pinta(v1,v2,false,false,eu?"VOCÊ COMEÇA!":nm.toUpperCase()+" COMEÇA!",null,J.primeiro);
  if(eu)somTique();
  await espera(1600);if(f!==ficha)return;if(f!==ficha)return;
  tela.hidden=true;tela.classList.remove("quem");
  if(eu){ocupado=false;poderInicioRodada();desenha()}
  else{J.vez="ele";vendo="ele";giraBomba();desenha();await espera(900);if(f!==ficha)return;if(f!==ficha)return;vezDele()}
}
