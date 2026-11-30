# Purim: gato protagonista da lore. Liberado desde o início. Poder "Faro de rua": prata e ouro mais perto da meta.
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s;assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
rep('var PERSOS=[\n','var PERSOS=[\n  {id:"purim",nome:"Purim",poder:"Faro de rua",desc:"Nas mesas, prata e ouro ficam 25% mais perto da meta."},\n')
rep('PS.sel=ult&&persoLiberado(ult)?ult:"capivara"','PS.sel=ult&&persoLiberado(ult)?ult:"purim"')
rep('onca:"Rainha"}','onca:"Rainha",purim:"Faro"}',2)
rep('MAQ_PRATA*(1-.05*nivel("fregues"))','(1+(MAQ_PRATA-1)*(1-faroPurim()))*(1-.05*nivel("fregues"))')
rep('MAQ_OURO*(1-.05*nivel("fregues"))','(1+(MAQ_OURO-1)*(1-faroPurim()))*(1-.05*nivel("fregues"))')
rep('function alvoPrata(){','function faroPurim(){return temPerso("purim")?.25+.1*nivHab("purim"):0}\nfunction alvoPrata(){')
rep('var TREINO={\n','var TREINO={\n  purim:{precos:[15,25],efeito:function(n){return "Prata e ouro "+(25+10*n)+"% mais perto"}},\n')
# 6 personagens: as vagas misteriosas completam a 2ª fileira
rep('for(var i=0;i<5;i++)g.insertAdjacentHTML','g.style.pointerEvents="none";for(var i=0;i<5;i++)g.insertAdjacentHTML')
rep('''x.style.height=c.offsetHeight+"px"})}''','''x.style.height=c.offsetHeight+"px"});
    var cs=f.querySelectorAll(".ps-card"),rP=cs.length%5,ws=g.querySelectorAll(".ps-fwrap"),qP=rP?10-cs.length:5;
    [].forEach.call(ws,function(w,i){w.style.display=i<qP?"":"none"});var g0=ws[0];if(rP&&g0){g0.style.gridColumnStart=rP+1;var u=cs[cs.length-1];g.style.setProperty("margin-top","0px","important");
      g.style.setProperty("margin-top",(u.getBoundingClientRect().top-g.getBoundingClientRect().top-3)+"px","important")}}''')
# destaque do protagonista
rep('$("ps-nome").textContent=lib?p.nome:"???";','$("ps-nome").textContent=lib?p.nome:"???";$("perso").classList.toggle("protag",PS.sel==="purim");')
css="""#perso .ps-card[data-p="purim"]{border-color:#e3b341;background-color:#4a2412;background-image:none;box-shadow:inset 0 0 0 2px #000,0 0 10px 2px rgba(227,179,65,.55),0 3px 0 #000}
#perso .ps-fwrap:has(.ps-card[data-p="purim"])::before{content:"";position:absolute;left:-3px;top:-5px;width:16px;height:16px;z-index:3;pointer-events:none;
  background:#ffd34d;clip-path:polygon(50% 0,63% 35%,100% 38%,71% 60%,80% 100%,50% 77%,20% 100%,29% 60%,0 38%,37% 35%);filter:drop-shadow(0 1px 0 #000)}
#perso .ps-card[data-p="purim"].sel{border-color:#ffe08a;box-shadow:inset 0 0 0 2px #000,0 0 0 2px #ffd34d,0 0 16px 4px rgba(255,211,77,.7),0 3px 0 #000}
#perso.protag .ps-palco{box-shadow:inset 0 0 0 2px #e3b341,inset 0 0 40px rgba(255,200,90,.25)}
"""
i=s.index('</style>');s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s);print('ok purim')
