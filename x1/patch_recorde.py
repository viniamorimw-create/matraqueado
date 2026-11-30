P='/home/claude/bozo/Matraqueado.html'
s=open(P,encoding='utf-8').read()
def r1(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
# pontuação acumulada da noitada
r1('function melhor(){','''var RECORDE_K="matraq-recorde-v1",BONUS_BC=100;
function recorde(){try{return parseInt(localStorage.getItem(RECORDE_K),10)||0}catch(e){return 0}}
function pontosEtapa(h){return h.pts+(h.pts>=h.alvo?h.pts-h.alvo:0)}   // cartela inteira + sobra (acima da meta / vantagem sobre o rival) conta em dobro
function pontosNoite(){var t=0;if(!R)return 0;(R.hist||[]).forEach(function(h){t+=pontosEtapa(h)});return t+(R.bcBonus?BONUS_BC:0)}
function melhor(){''')
r1('''  var feitas=venceu?FASES:R.fase-1;
  R.estado="fim";''','''  var feitas=venceu?FASES:R.fase-1;
  R.estado="fim";if(venceu)R.bcBonus=1;
  var noite=pontosNoite(),recAnt=recorde(),novoRec=noite>recAnt;
  try{if(novoRec)localStorage.setItem(RECORDE_K,String(noite))}catch(e){}''')
r1('''    "Chegou até: <b>"+melhorTxt(feitas)+"</b>",''','''    'Pontos da noite: <b style="font-size:1.35em;color:#8a1414">'+noite.toLocaleString("pt-BR")+'</b>'+(novoRec?' <b style="color:#a8560e">· Novo recorde!</b>':'<span class="pn-pouco">Recorde: '+recAnt.toLocaleString("pt-BR")+'</span>'),
    "Chegou até: <b>"+melhorTxt(feitas)+"</b>",''')
r1('$("sl-sub").innerHTML=subSlot();','$("sl-sub").innerHTML=subSlot()+(function(){var h=R.hist[R.hist.length-1];return h?\'<br><span class="sl-noite">+\'+pontosEtapa(h)+\' · Noite: <b>\'+pontosNoite().toLocaleString("pt-BR")+\'</b> pts</span>\':""})();')
r1('encerra:function(v,p){encerraRun(v,p)}};','encerra:function(v,p){encerraRun(v,p)},nova:function(p){novaRunCom(p)},noite:function(){return pontosNoite()},recorde:function(){return recorde()}};')
# backup leva o recorde
r1('return "MTQ1-"+btoa(','o.rc=recorde();return "MTQ1-"+btoa(')
r1('if(o.m>melhor())localStorage.setItem("matraq-melhor-v7",String(o.m));','if(o.m>melhor())localStorage.setItem("matraq-melhor-v7",String(o.m));if(o.rc>recorde())localStorage.setItem(RECORDE_K,String(o.rc));')
open(P,'w',encoding='utf-8').write(s);print('ok')
