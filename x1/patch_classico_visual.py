P='/home/claude/bozo/Matraqueado.html'
s=open(P,encoding='utf-8').read()
def r1(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
# visual da noitada também no clássico (só aparência: regras e pontos intocados)
r1('document.body.classList.toggle("surv",!!R);cenaNoite();','document.body.classList.toggle("surv",true);document.body.classList.toggle("classico",!R);cenaNoite();')
r1('var c=$("cena-n");c.hidden=!R;\n  if(R&&!cenaN&&','var c=$("cena-n");c.hidden=false;\n  if(!cenaN&&')
r1('(function quadro(now){if(!R||c.hidden){cenaN=false;return}','(function quadro(now){if(c.hidden){cenaN=false;return}')
open(P,'w',encoding='utf-8').write(s);print('ok')
s=open(P,encoding='utf-8').read()
r1("""p+='<div class="placa rodada px"><span>Rodada</span><b>'+(S.fim?CATS.length:rodada())+'/'+CATS.length+'</b></div>';""",
"""p+='<div class="placa rodada px"><span class="selo">CLÁSSICO</span><b>'+(S.fim?CATS.length:rodada())+'/'+CATS.length+'</b>'+(function(){var h='',u=S.fim?CATS.length:rodada()-1;for(var j=0;j<CATS.length;j++)h+='<i class="'+(j<u?'u':j===u?'a':'f')+'"></i>';return '<i class="cart" aria-hidden="true">'+h+'</i>'})()+'</div>';""")
open(P,'w',encoding='utf-8').write(s);print('ok2')
s=open(P,encoding='utf-8').read()
r1('''  if(!R||!window.matchMedia("(min-width:960px) and (min-aspect-ratio:4/3)").matches){el.classList.add("vazio");return}''',
'''  if(!window.matchMedia("(min-width:960px) and (min-aspect-ratio:4/3)").matches||(!R&&!S)){el.classList.add("vazio");return}
  if(!R){el.classList.remove("vazio");   // clássico: placar e atalhos no painel do lado
    var lin="";for(var i=0;i<S.jogadores;i++)lin+='<div class="lp-jog'+(i===S.vez&&!S.fim?' vez':'')+'"><span>'+esc(nomeJog(i))+'</span><b>'+total(S.scores[i])+'</b></div>';
    el.innerHTML='<h3>Modo Clássico</h3><div>10 rodadas, uma cartela. Faça o máximo de pontos.</div><div class="lp-placar">'+lin+'</div><small>Atalhos: Espaço joga · 1 a 5 guardam os dados.</small>';return}''')
css='''
#lado-pc .lp-placar{display:flex;flex-direction:column;gap:6px;margin-top:6px}
#lado-pc .lp-jog{display:flex;justify-content:space-between;align-items:baseline;padding:6px 10px;border:2px solid #3a4560;background:#1d2438;font-size:18px}
#lado-pc .lp-jog b{font-family:var(--f-display);font-weight:400;font-size:30px;color:#fff2d6}
#lado-pc .lp-jog.vez{border-color:#e3a33a}#lado-pc .lp-jog.vez span{color:#ffcf6a}
'''
i=s.index('</style>');s=s[:i]+css+s[i:]
open(P,'w',encoding='utf-8').write(s);print('ok3')
