# Mesa de treino (mesa do barman): melhora as habilidades dos personagens com fichas
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s;assert s.count(a)==1,a[:60];s=s.replace(a,b)
# --- efeitos por nível ---
rep('x=(temPerso("capivara")?10:0)+5*nivel("pavio")','x=(temPerso("capivara")?10+5*nivHab("capivara"):0)+5*nivel("pavio")')
rep('*(temPerso("lobo")?2:1)*f','*(temPerso("lobo")?2+.5*nivHab("lobo"):1)*f')
rep('if(temPerso("arara"))esc.push(pegaBonus(sorteiaRar(w),esc));','if(temPerso("arara"))for(var ka=0;ka<1+nivHab("arara");ka++)esc.push(pegaBonus(sorteiaRar(w),esc));')
rep('R.relics.push(raras[Math.floor(Math.random()*raras.length)].id)}','R.relics.push(raras[Math.floor(Math.random()*raras.length)].id);if(nivHab("onca")>=1){var ii=BONUS.filter(function(b){return b.t==="item"&&b.r==="i"});if(ii.length)R.itens.push(ii[Math.floor(Math.random()*ii.length)].id)}}')
rep('modoLing=false;R.lingua=true;var antes','modoLing=false;R.lingN=(R.lingN||0)+1;R.lingua=R.lingN>=1+nivHab("tamandua");var antes')
rep('R.rext=false;R.lingua=false;modoLing=false;','R.rext=false;R.lingua=false;R.lingN=0;modoLing=false;')
# --- dados e funções ---
js=r'''
var TREINO_K="matraq-treino-v1";
var TREINO={
  capivara:{precos:[10,18,28],efeito:function(n){return "Garrafa aguenta +"+(10+5*n)+" pontos"}},
  tamandua:{precos:[20,35],efeito:function(n){return "Língua "+(1+n)+"× por mesa"}},
  arara:{precos:[25],efeito:function(n){return "Caça-níquel com +"+(1+n)+" opç"+(n?"ões":"ão")}},
  lobo:{precos:[15,25],efeito:function(n){return "Desconto da maldição "+(2+.5*n).toString().replace(".",",")+"×"}},
  onca:{precos:[30],efeito:function(n){return n?"Bênção rara + item incomum":"Começa com 1 bênção rara"}}
};
function lerTreino(){try{return JSON.parse(localStorage.getItem(TREINO_K))||{}}catch(e){return {}}}
function nivHab(id){return lerTreino()[id]|0}
function abreTreino(){pintaTreino();$("treino").hidden=false;$("treino").scrollTop=0}
function pintaTreino(ok){
  var d=lerSave(),t=lerTreino();$("tr-fichas").innerHTML=fichasTxt(d.fichas);
  $("tr-lista").innerHTML=PERSOS.map(function(p){
    var T=TREINO[p.id],n=t[p.id]|0,max=T.precos.length,pr=T.precos[n],lib=persoLiberado(p.id),pips="";
    for(var k=0;k<max;k++)pips+='<b class="'+(k<n?"on":"")+'"></b>';
    var bt=!lib?'<button type="button" class="rolar px" disabled>🔒</button>':
      n>=max?'<button type="button" class="rolar px" disabled>MÁX</button>':
      '<button type="button" class="rolar px" data-tr="'+p.id+'"'+(d.fichas<pr?" disabled":"")+'><i style="font-style:normal">'+pr+'</i> fichas</button>';
    return '<div class="bc-item tr-item'+(lib?"":" trava")+(ok===p.id?" ok":"")+'"><i class="tr-ic" data-p="'+p.id+'"></i>'+
      '<div class="bc-nome px">'+(lib?p.nome+" · "+p.poder:"Bloqueado")+'</div>'+
      '<div class="bc-desc">'+(lib?T.efeito(n)+(n<max?' <span class="tr-prox">→ '+T.efeito(n+1)+'</span>':""):"Libere o personagem para treinar.")+'</div>'+
      '<div class="bc-nv">'+pips+'</div>'+bt+'</div>'}).join("");
  [].forEach.call($("tr-lista").querySelectorAll(".tr-ic"),function(el){var a=PERSO_ARTE&&PERSO_ARTE[el.dataset.p];if(a&&a.b){el.style.backgroundImage="url("+a.b.src+")";el.style.backgroundSize="400% 100%"}});
}
$("tr-lista").addEventListener("click",function(e){
  var b=e.target.closest("[data-tr]");if(!b||b.disabled)return;
  var id=b.dataset.tr,T=TREINO[id],t=lerTreino(),n=t[id]|0,pr=T.precos[n],d=lerSave();if(pr==null||d.fichas<pr)return;
  d.fichas-=pr;gravaSave(d);t[id]=n+1;try{localStorage.setItem(TREINO_K,JSON.stringify(t))}catch(x){}
  somFica(true);pintaTreino(id);psPerfil();
});
$("tr-voltar").addEventListener("click",function(){$("treino").hidden=true;psPerfil()});
$("ps-treino").addEventListener("click",abreTreino);
'''
rep('// código de backup: save + personagens liberados + melhor noitada','/* mesa de treino */'+js+'// código de backup: save + personagens liberados + melhor noitada')
# --- tela e botão ---
html='''<div class="inicio" id="treino" hidden><div class="col">
<div class="bc-topo"><h2 class="bc-tit px">MESA DE TREINO<small>O barman ensina. Melhore a habilidade de cada personagem.</small></h2><span class="bc-fichas px" id="tr-fichas"><i></i>0</span></div>
<div class="bc-lista" id="tr-lista"></div>
<button type="button" id="tr-voltar" class="rolar px">VOLTAR</button></div></div>
'''
k=s.index('<div class="inicio" id="balcao"');s=s[:k]+html+s[k:]
rep('<button class="px" id="ps-stats" type="button">Suas noitadas</button>','<div class="ps-extras"><button class="px" id="ps-treino" type="button">Mesa de treino</button><button class="px" id="ps-stats" type="button">Suas noitadas</button></div>')
css='''
.ps-extras{display:flex;gap:6px;width:100%}
.ps-extras #ps-stats,.ps-extras #ps-treino{flex:1;display:block;margin:6px 0 2px;padding:7px 0;font-size:17px;letter-spacing:1px;color:#e8d3a8;background:rgba(20,6,8,.75);border:2px solid #7a5a2e;border-radius:4px;cursor:pointer}
.ps-extras #ps-treino{color:#ffd75a;border-color:#a8782e}
#treino .tr-ic{width:46px;height:46px;border:2px solid #c9952e;border-radius:4px;background:#2a0c10 0 0/400% 100% no-repeat;image-rendering:pixelated}
#treino .tr-item.trava .tr-ic{filter:brightness(0) opacity(.6)}
#treino .tr-prox{color:#7ad07a}
#treino .bc-nv b.on{background:#ffd75a!important}
#treino #tr-voltar{margin-top:10px}
'''
import re
cop=[]
for m in re.finditer(r'(?<=[}\n])([^{}@]*#balcao[^{}]*)\{([^}]*)\}',s):
    sel=m.group(1).strip()
    if '#bc' in sel and '#balcao' not in sel:continue
    cop.append(sel.replace('#balcao','#treino').replace('[data-upg]','[data-tr]')+'{'+m.group(2)+'}')
print('copiadas',len(cop))
css='\n'.join(cop)+css
i=s.rindex('</style>',0,s.index('<body'));s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s);print('ok treino')
