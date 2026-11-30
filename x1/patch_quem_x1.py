#!/usr/bin/env python3
# Duelo: quem começa é decidido no dado, como no jogo de bar. Assim que o adversário senta (ou depois da abertura do chefe),
# ele rola um dado, depois o jogador. O mais alto começa; empate rola de novo. Se o adversário começa, cada rodada é ele e depois você.
p = '/home/claude/x1/base.html'
s = open(p, encoding='utf-8').read()
def r1(a, c):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, c)

CSS = '''
.tela.quem{align-items:center;background:rgba(5,5,7,.5);padding-bottom:16px}
.tela.quem .cx{position:relative;background:#141b2b;border:3px solid #d49a48;border-radius:6px;padding:14px 14px 12px;
  box-shadow:inset 0 0 0 3px #2a1408,inset 0 0 0 5px #8a5a24,0 0 0 3px #2a1408,0 0 0 6px #6b3a1a,0 6px 0 6px #000}
.tela.quem .cx::before{content:"";position:absolute;inset:7px;pointer-events:none;
  background:url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyOCIgaGVpZ2h0PSIyOCIgdmlld0JveD0iMCAwIDI4IDI4Ij48ZyB0cmFuc2Zvcm09InJvdGF0ZSgwIDE0IDE0KSIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjZDQ5YTQ4IiBzdHJva2Utd2lkdGg9IjIiIHN0cm9rZS1saW5lY2FwPSJzcXVhcmUiPjxwYXRoIGQ9Ik0zIDI1VjhxMC01IDUtNWgxNyIvPjxwYXRoIGQ9Ik04IDIwdi03cTAtNSA1LTVoNyIvPjxwYXRoIGQ9Ik0xMyAxNHEyLTEgMyAxIi8+PGNpcmNsZSBjeD0iMyIgY3k9IjMiIHI9IjEuNiIgZmlsbD0iI2Q0OWE0OCIgc3Ryb2tlPSJub25lIi8+PC9nPjwvc3ZnPg==) 0 0 no-repeat,url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyOCIgaGVpZ2h0PSIyOCIgdmlld0JveD0iMCAwIDI4IDI4Ij48ZyB0cmFuc2Zvcm09InJvdGF0ZSg5MCAxNCAxNCkiIGZpbGw9Im5vbmUiIHN0cm9rZT0iI2Q0OWE0OCIgc3Ryb2tlLXdpZHRoPSIyIiBzdHJva2UtbGluZWNhcD0ic3F1YXJlIj48cGF0aCBkPSJNMyAyNVY4cTAtNSA1LTVoMTciLz48cGF0aCBkPSJNOCAyMHYtN3EwLTUgNS01aDciLz48cGF0aCBkPSJNMTMgMTRxMi0xIDMgMSIvPjxjaXJjbGUgY3g9IjMiIGN5PSIzIiByPSIxLjYiIGZpbGw9IiNkNDlhNDgiIHN0cm9rZT0ibm9uZSIvPjwvZz48L3N2Zz4=) 100% 0 no-repeat,url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyOCIgaGVpZ2h0PSIyOCIgdmlld0JveD0iMCAwIDI4IDI4Ij48ZyB0cmFuc2Zvcm09InJvdGF0ZSgxODAgMTQgMTQpIiBmaWxsPSJub25lIiBzdHJva2U9IiNkNDlhNDgiIHN0cm9rZS13aWR0aD0iMiIgc3Ryb2tlLWxpbmVjYXA9InNxdWFyZSI+PHBhdGggZD0iTTMgMjVWOHEwLTUgNS01aDE3Ii8+PHBhdGggZD0iTTggMjB2LTdxMC01IDUtNWg3Ii8+PHBhdGggZD0iTTEzIDE0cTItMSAzIDEiLz48Y2lyY2xlIGN4PSIzIiBjeT0iMyIgcj0iMS42IiBmaWxsPSIjZDQ5YTQ4IiBzdHJva2U9Im5vbmUiLz48L2c+PC9zdmc+) 100% 100% no-repeat,url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyOCIgaGVpZ2h0PSIyOCIgdmlld0JveD0iMCAwIDI4IDI4Ij48ZyB0cmFuc2Zvcm09InJvdGF0ZSgyNzAgMTQgMTQpIiBmaWxsPSJub25lIiBzdHJva2U9IiNkNDlhNDgiIHN0cm9rZS13aWR0aD0iMiIgc3Ryb2tlLWxpbmVjYXA9InNxdWFyZSI+PHBhdGggZD0iTTMgMjVWOHEwLTUgNS01aDE3Ii8+PHBhdGggZD0iTTggMjB2LTdxMC01IDUtNWg3Ii8+PHBhdGggZD0iTTEzIDE0cTItMSAzIDEiLz48Y2lyY2xlIGN4PSIzIiBjeT0iMyIgcj0iMS42IiBmaWxsPSIjZDQ5YTQ4IiBzdHJva2U9Im5vbmUiLz48L2c+PC9zdmc+) 0 100% no-repeat}
.tela.quem .cx h2.qm-tit{position:relative;margin:0 0 2px;font-family:var(--f-display);font-weight:400;font-size:40px;line-height:.88;letter-spacing:1px;color:#f0a83a;
  text-shadow:2px 0 #3a1a08,-2px 0 #3a1a08,0 2px #3a1a08,0 -2px #3a1a08,2px 2px #3a1a08,-2px 2px #3a1a08,2px -2px #3a1a08,-2px -2px #3a1a08,0 5px 0 #1a0c04}
.qm-tit::before,.qm-tit::after{content:"";position:absolute;top:10px;width:44px;height:16px;background:url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSI0NCIgaGVpZ2h0PSIxNiIgdmlld0JveD0iMCAwIDQ0IDE2Ij48cGF0aCBkPSJNMiAxMnExMC0xMCAyNC02cTggMyAxMi0ycS0yIDctMTAgNnEtMTAtMi0yNiAyeiIgZmlsbD0iI2M4MzAyYSIgc3Ryb2tlPSIjM2EwZDEyIiBzdHJva2Utd2lkdGg9IjEiLz48L3N2Zz4=) no-repeat}
.qm-tit::before{left:2px;transform:scaleX(-1)}.qm-tit::after{right:2px}
.tela.quem .cx p.qm-sub{font-size:15px;color:var(--creme);margin:6px 0 4px}
.qm{display:flex;justify-content:space-around;align-items:flex-start;margin:8px 0 2px}
.qm>div{display:flex;flex-direction:column;align-items:center;gap:10px;min-width:130px}
.qm span{position:relative;isolation:isolate;font-family:var(--f-display);font-size:24px;letter-spacing:1px;color:var(--creme);padding:3px 26px 4px;
  background:#d49a48;clip-path:polygon(0 50%,14px 0,calc(100% - 14px) 0,100% 50%,calc(100% - 14px) 100%,14px 100%)}
.qm span::before{content:"";position:absolute;inset:2px;z-index:-1;background:#4a2414;
  clip-path:polygon(0 50%,13px 0,calc(100% - 13px) 0,100% 50%,calc(100% - 13px) 100%,13px 100%)}
.qm .dado,.qm .qm-vazio{width:62px;height:62px;flex:none}
.qm .qm-vazio{border:3px dashed rgba(241,217,168,.3);border-radius:10px}
.qm .ganha{filter:drop-shadow(0 0 3px #ffd23e) drop-shadow(0 0 9px #e3a33a)}
.qm-div{display:flex;align-items:center;justify-content:center;gap:8px;margin:8px auto 4px;width:64%;color:#e3a33a;font-size:18px;line-height:1}
.qm-div::before,.qm-div::after{content:"";flex:1;height:2px;background:#b07a34}
.qm-msg{min-height:44px;display:flex;align-items:center;justify-content:center;font-family:var(--f-display);font-size:24px;color:var(--creme);letter-spacing:1px}
.qm-faixa{display:inline-block;white-space:nowrap;margin:2px -6px 0;padding:6px 30px 8px;font-family:var(--f-display);font-size:30px;letter-spacing:1px;color:#2a1208;
  background:linear-gradient(#f6c860,#d8932e);filter:drop-shadow(0 3px 0 #3a1a08);
  clip-path:polygon(0 0,100% 0,calc(100% - 16px) 50%,100% 100%,0 100%,16px 50%)}
.cx button#qm-rolar{margin-top:6px}.cx button#qm-rolar[disabled]{opacity:.5}
'''
i = s.index('</style>'); s = s[:i] + CSS + s[i:]

JS = r'''
/* ---------- quem começa: dado mais alto ---------- */
async function quemComeca(){
  var f=ficha;
  for(;;){   // espera o adversário sentar (e a abertura do chefe acabar)
    var ch=CENA.chega,C=CHG[CFG.look];
    if(!INTRO&&!(ch&&C&&CENA.t-ch.t0<3.3))break;
    await espera(150);if(f!==ficha)return;
  }
  await espera(350);if(f!==ficha)return;
  var nm=nomeR(),v1=0,v2=0,tela=$("tela"),cx=$("cx");
  function pinta(a,b,rolA,rolB,msg,bt,gan){
    var fim=gan?'<span class="qm-faixa">'+msg+'</span>':msg||"";
    cx.innerHTML='<h2 class="qm-tit">QUEM<br>COMEÇA?</h2><p class="qm-sub">Cada um rola um dado. O mais alto começa.</p>'+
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
    await espera(700);if(f!==ficha)return;
    v1=await rola("ele");if(f!==ficha)return;
    pinta(v1,0,false,false,nm+" tirou "+v1+".","rolar");
    await new Promise(function(ok){$("qm-rolar").onclick=ok});if(f!==ficha)return;
    v2=await rola("eu");if(f!==ficha)return;
    if(v1!==v2)break;
    pinta(v1,v2,false,false,"Empate! De novo.",null);
    await espera(1300);if(f!==ficha)return;
  }
  var eu=v2>v1;J.primeiro=eu?"eu":"ele";
  pinta(v1,v2,false,false,eu?"VOCÊ COMEÇA!":nm.toUpperCase()+" COMEÇA!",null,J.primeiro);
  if(eu)somTique();
  await espera(1600);if(f!==ficha)return;
  tela.hidden=true;tela.classList.remove("quem");
  if(eu){ocupado=false;poderInicioRodada();desenha()}
  else{J.vez="ele";vendo="ele";giraBomba();desenha();await espera(900);if(f!==ficha)return;vezDele()}
}
'''
r1('/* ---------- a conta da bomba ---------- */', JS + '/* ---------- a conta da bomba ---------- */')

# novo duelo: começa travado até o sorteio
r1('''  $("tela").hidden=true;desenha();
}''', '''  $("tela").hidden=true;$("tela").classList.remove("quem");J.primeiro="eu";ocupado=true;desenha();quemComeca();
}''')
# o resultado não pode herdar o visual do sorteio
r1('''  $("tela").hidden=false;
  $("de-novo").onclick=''', '''  $("tela").classList.remove("quem");$("tela").hidden=false;
  $("de-novo").onclick=''')

# jogador anota: se ele começou, vez do adversário; se o adversário começou, a rodada fecha
r1('''  J.vez="ele";giraBomba();desenha();
  await espera(900);
  vezDele();
}''', '''  if(J.primeiro==="ele"){confere();return}   // o adversário já jogou nesta rodada
  J.vez="ele";giraBomba();desenha();
  await espera(900);
  vezDele();
}''')
# adversário anota: se ele começou, passa para o jogador
r1('''  J.dados=[0,0,0,0,0];J.guard=[false,false,false,false,false];CENA.dadosDele=null;
  confere();''', '''  J.dados=[0,0,0,0,0];J.guard=[false,false,false,false,false];CENA.dadosDele=null;
  if(J.primeiro==="ele"){J.vez="eu";vendo="eu";giraBomba();J.nova=null;ocupado=false;poderInicioRodada();desenha();return}
  confere();''')
# a bomba gira até quem perde só se estiver do outro lado
assert s.count('if(perde==="eu"){giraBomba();await espera(800)}')==2
s = s.replace('if(perde==="eu"){giraBomba();await espera(800)}', 'if(perde!==J.vez){giraBomba();await espera(800)}')
r1('CENA.alvo+=per==="eu"?Math.PI:2*Math.PI;', 'CENA.alvo+=per!==J.vez?Math.PI:2*Math.PI;')
# próxima rodada: quem começou joga primeiro
r1('''  J.vez="eu";vendo="eu";giraBomba();J.nova=null;ocupado=false;poderInicioRodada();desenha();
}''', '''  if(J.primeiro==="ele"){J.vez="ele";vendo="ele";giraBomba();J.nova=null;desenha();await espera(900);vezDele();return}
  J.vez="eu";vendo="eu";giraBomba();J.nova=null;ocupado=false;poderInicioRodada();desenha();
}''')
open(p, 'w', encoding='utf-8').write(s); print('ok')
