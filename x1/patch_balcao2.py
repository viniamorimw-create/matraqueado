# Balcão: 14 vantagens novas (efeitos + ícones)
import base64,io
from PIL import Image
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s;assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
NOVOS='''  {id:"sorte",nome:"Copo da sorte",preco:[15,30],desc:function(n){return "+"+Math.max(1,n)+" lance na 1ª rodada de cada mesa."}},
  {id:"mao",nome:"Mão quente",preco:[8,14,22],desc:function(n){return "+"+(2*Math.max(1,n))+" pontos em Full, Seguida e Quadrada."}},
  {id:"bocab",nome:"Boca boa",preco:[10,18],desc:function(n){return "Bônus de boca: +"+(5+3*Math.max(1,n))+" (era +5)."}},
  {id:"sena",nome:"Sena caprichada",preco:[6,12],desc:function(n){return "+"+(3*Math.max(1,n))+" pontos ao anotar a Sena."}},
  {id:"risco",nome:"Risco calculado",preco:[7],desc:function(){return "Riscar uma casa vale 2 pontos em vez de zero."}},
  {id:"fregues",nome:"Freguês da casa",preco:[9,16],desc:function(n){return "Prata e ouro "+(5*Math.max(1,n))+"% mais fáceis nas mesas."}},
  {id:"tampa",nome:"Tampa reforçada",preco:[22],desc:function(){return "Uma vez por duelo, a garrafa não estoura em você."}},
  {id:"gelo",nome:"Gelo no balde",preco:[10,18],desc:function(n){return "Nos duelos, a garrafa aguenta "+(10*Math.max(1,n))+"% a mais."}},
  {id:"saca",nome:"Saca-rolhas",preco:[12,20],desc:function(n){return "Cada duelo começa com você +"+(5*Math.max(1,n))+" pontos."}},
  {id:"bolso",nome:"Bolso fundo",preco:[20],desc:function(){return "+1 espaço para itens (4 no total)."}},
  {id:"ficha",nome:"Ficha extra na máquina",preco:[25],desc:function(){return "O caça-níquel mostra +1 opção."}},
  {id:"garcom",nome:"Garçom amigo",preco:[24],desc:function(){return "Cada duelo vencido rende 1 item comum."}},
  {id:"frio",nome:"Sangue frio",preco:[15],desc:function(){return "Contra os chefes, a garrafa aguenta +8 pontos."}},
  {id:"gorjeta",nome:"Gorjeta generosa",preco:[15,25],desc:function(n){return "+"+(10*Math.max(1,n))+"% de fichas ganhas."}}'''
rep('  {id:"chance",nome:"Segunda chance",preco:[30],desc:function(){return "Uma vez por noitada, perdeu uma mesa ou duelo? Joga de novo do começo dela."}}];',
    '  {id:"chance",nome:"Segunda chance",preco:[30],desc:function(){return "Uma vez por noitada, perdeu uma mesa ou duelo? Joga de novo do começo dela."}},\n'+NOVOS+'];')
# níveis guardados nos mods da noitada (pontosBase roda muitas vezes)
rep('  M=m;\n}','  var nv0=lerSave().nv;m.up={};["mao","bocab","sena","risco"].forEach(function(k){m.up[k]=nv0[k]|0});\n  MAX_ITENS=3+(nv0.bolso|0);document.body.classList.toggle("bolso4",MAX_ITENS>3);\n  M=m;\n}')
# pontuação
rep('var max=Math.max.apply(null,c),b5=boca?5:0,','var max=Math.max.apply(null,c),b5=boca?5+3*((m&&m.up&&m.up.bocab)||0):0,')
rep('  if(m&&m.dobra[cat.id])v*=2;\n','  if(m&&m.up&&v>0){if(/^(full|seq|quadra)$/.test(cat.id))v+=2*m.up.mao;if(cat.n===6)v+=3*m.up.sena}\n  if(m&&m.up&&m.up.risco&&v===0)v=2;\n  if(m&&m.dobra[cat.id])v*=2;\n')
# medalhas
rep('precisa()*MAQ_PRATA))}','precisa()*MAQ_PRATA*(1-.05*nivel("fregues"))))}')
rep('precisa()*MAQ_OURO))}','precisa()*MAQ_OURO*(1-.05*nivel("fregues"))))}')
# duelos: limites
rep('x=(temPerso("capivara")?10+5*nivHab("capivara"):0)+5*nivel("pavio");for(i=0;i<D.rod;i++)out.push(Math.round((D.l0-(D.l0-25)*i/(D.rod-1))/5)*5+x);return out}',
    'x=(temPerso("capivara")?10+5*nivHab("capivara"):0)+5*nivel("pavio")+(CHEFES[R.fase]?8*nivel("frio"):0),g=1+.1*nivel("gelo");for(i=0;i<D.rod;i++)out.push(Math.round((Math.round((D.l0-(D.l0-25)*i/(D.rod-1))/5)*5+x)*g));return out}')
rep('    lances:3+(M&&M.lance?1:0),velha:VELHA,','    lances:3+(M&&M.lance?1:0),velha:VELHA,tampa:nivel("tampa")>0,ptsIni:5*nivel("saca"),')
rep('J={rod:0,vez:"eu",eu:{sc:{},tot:0},','J={rod:0,vez:"eu",eu:{sc:{},tot:(E().ptsIni|0)},')
rep('async function confere(){\n  var f=ficha;\n  var d=dif(),L=limite(),perde=J.eu.tot<J.ele.tot?"eu":"ele";\n  if(d>L){',
    'function tampaSegura(perde){if(perde!=="eu"||!E().tampa)return false;if(J.tampaAgora)return true;if(J.tampaUsada)return false;J.tampaUsada=J.tampaAgora=true;aviso("A TAMPA SEGUROU!","");return true}\nasync function confere(){\n  var f=ficha;\n  J.tampaAgora=false;var d=dif(),L=limite(),perde=J.eu.tot<J.ele.tot?"eu":"ele";\n  if(d>L&&!tampaSegura(perde)){')
rep('  if(dif()>limite()){if(perde!==J.vez){giraBomba();await espera(800);if(f!==ficha)return}explode(perde);return;}','  if(dif()>limite()&&!tampaSegura(perde)){if(perde!==J.vez){giraBomba();await espera(800);if(f!==ficha)return}explode(perde);return;}')
# caça-níquel, garçom, gorjeta, copo da sorte
rep('    R.estado="slot";\n    R.slot={ids:','    for(var kf=0;kf<nivel("ficha");kf++)esc.push(pegaBonus(sorteiaRar(w),esc));   // balcão: ficha extra\n    R.estado="slot";\n    R.slot={ids:')
rep('  if(res.vence){ganhaFichas(3+(res.bomba?2:0));contaSt("duelos");contaSt("fases")}',
    '  if(res.vence){ganhaFichas(3+(res.bomba?2:0));contaSt("duelos");contaSt("fases");\n    if(nivel("garcom")&&R.itens.length<MAX_ITENS){var ic=BONUS.filter(function(b){return b.t==="item"&&b.r==="c"});if(ic.length){R.itens.push(ic[Math.floor(Math.random()*ic.length)].id);salvaRun()}}}')
rep('  if(!n)return;var d=lerSave();d.fichas+=n;','  if(!n)return;if(n>0)n=Math.round(n*(1+.1*nivel("gorjeta")));var d=lerSave();d.fichas+=n;')
rep('  if(R.duelo){R.mald=null;R.maldCasa=null}\n','  if(!R.duelo&&nivel("sorte"))S.extra=(S.extra||0)+nivel("sorte");   // balcão: copo da sorte\n  if(R.duelo){R.mald=null;R.maldCasa=null}\n')
rep("h+='<button type=\"button\" class=\"'+cls+' pode'+(p>0?' bom':'')+'\" data-cat=","var rz=M&&M.up&&M.up.risco&&p===2&&!c.n;h+='<button type=\"button\" class=\"'+cls+' pode'+(p>0&&!rz?' bom':'')+'\" data-cat=")
rep("(S.boca&&!c.n?tag:''):","(S.boca&&!c.n&&!rz?tag:''):")
# ícones
IC={"sorte":"copo_sorte","mao":"mao_quente","bocab":"boca_boa","sena":"sena_caprichada","risco":"risco_calculado","fregues":"fregues_casa","tampa":"tampa_reforcada",
    "gelo":"gelo_balde","saca":"saca_rolhas","bolso":"bolso_fundo","ficha":"ficha_maquina","garcom":"garcom_amigo","frio":"sangue_frio","gorjeta":"gorjeta_generosa"}
vs=[]
for k,f in IC.items():
    im=Image.open('/home/claude/arte/icones_balcao/%s.png'%f).convert('RGBA').resize((96,96),Image.LANCZOS);b=io.BytesIO();im.save(b,'PNG',optimize=True)
    vs.append('--vt-%s:url(data:image/png;base64,%s)'%(k,base64.b64encode(b.getvalue()).decode()))
css=':root{'+';'.join(vs)+'}\nbody.bolso4 #slots{grid-template-columns:repeat(5,1fr)!important}\nbody.bolso4 #slots .b4{font-size:12px!important}\n'
i=s.index('</style>');s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s);print('ok balcao2')
