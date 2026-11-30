# Só o Purim começa liberado; os outros abrem por metas diferentes
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s;assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
rep('desc:"Nos duelos, a garrafa aguenta 10 pontos a mais de diferença antes de estourar."}','desc:"Nos duelos, a garrafa aguenta 10 pontos a mais de diferença antes de estourar.",trava:"Vença o Rival 1 para liberar."}')
rep('desc:"Uma vez por mesa, rola de novo um dado sem gastar lance (botão Língua)."}','desc:"Uma vez por mesa, rola de novo um dado sem gastar lance (botão Língua).",trava:"Faça 120 pontos na Mesa 1 para liberar."}')
rep('desc:"A caça-níquel mostra sempre uma opção a mais para escolher."}','desc:"A caça-níquel mostra sempre uma opção a mais para escolher.",trava:"Tire ouro em uma mesa para liberar."}')
rep('trava:"Vença o duelo da Mesa 2 (Rival 2) para liberar."','trava:"Chegue à Mesa 3 para liberar."')
rep('trava:"Vença uma noitada para liberar."','trava:"Vença o Black Cat para liberar."')
rep('{o.lobo=1;o.onca=1}','{o.capivara=o.tamandua=o.arara=o.lobo=o.onca=1}')
# avisos
rep('function temPerso(id){','function liberaMeta(id,nome){if(persoLibera(id))setTimeout(function(){faixa("NOVO PERSONAGEM",nome+" liberado","o");somFim()},900)}\nfunction temPerso(id){')
rep('if(res.vence&&R.fase===4&&persoLibera("lobo"))setTimeout(function(){faixa("NOVO PERSONAGEM","Lobo-guará liberado","o");somFim()},400);',
    'if(res.vence&&R.fase===2)liberaMeta("capivara","Capivara");if(res.vence&&R.fase===4)liberaMeta("lobo","Lobo-guará");')
rep('if(R.fichaFase!==R.fase){R.fichaFase=R.fase;ganhaFichas(3);contaSt("fases")}',
    'if(R.fichaFase!==R.fase){R.fichaFase=R.fase;ganhaFichas(3);contaSt("fases")}\n    if(R.fase===1&&pts>=120)liberaMeta("tamandua","Tamanduá");if(nivelMaq(pts)===2)liberaMeta("arara","Arara-azul");')
# padrões que apontavam pra capivara
rep('return localStorage.getItem("matraq-perso-ult")}catch(e){return null}})()||"capivara"','return localStorage.getItem("matraq-perso-ult")}catch(e){return null}})()||"purim"')
open(p,'w',encoding='utf-8').write(s);print('ok metas perso')
