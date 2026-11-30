#!/usr/bin/env python3
# Lado do jogo: passa ao duelo todos os bônus da noitada (cfg.ext). Roda depois de patch_maquina.py, antes de integra.py.
p = '/home/claude/bozo/Matraqueado-antes-x1.html'
s = open(p, encoding='utf-8').read()
a = '''    pontosEu:function(id,d,boca){return pontos(CATS.filter(function(c){return c.id===id})[0],d,boca)},   // as relíquias valem no duelo
    aoFim:fimDuelo,'''
assert s.count(a) == 1
s = s.replace(a, '''    pontosEu:function(id,d,boca){var p=pontos(CATS.filter(function(c){return c.id===id})[0],d,boca);return M&&M.gor&&p>0?Math.round(p*(1+M.gor)):p},   // relíquias e gorjeta valem no duelo
    ext:extDuelo(),
    aoFim:fimDuelo,''')
b = 'function fimDuelo(res){'
assert s.count(b) == 1
s = s.replace(b, '''// tudo o que a noitada dá ao jogador, levado para o duelo: quarto lance, dados coloridos, itens, rolamento extra, combo de cores, consolação e gorjeta
function extDuelo(){
  return {
    lances:3+(M&&M.lance?1:0),
    classeDado:function(i,v,lancou){var cl="";if(!M)return cl;
      M.gem.forEach(function(x){if(x.i===i){cl+=" m-gem";if(lancou&&v===x.f)cl+=" dup"}});
      if(M.verm===i){cl+=" m-verm";if(lancou&&v===1)cl+=" vale6"}if(M.azul===i)cl+=" m-azul";return cl},
    extraAoAnotar:function(id,p,d){var x=0,t=[],c;
      if(M&&M.consol&&p===0){x+=5;t.push("consolação")}
      c=p>0?comboCores(d):0;if(c){x+=c;t.push("cores")}
      if(x&&M&&M.gor)x=Math.round(x*(1+M.gor));
      return {pts:x,txt:t.join(" + ")}},
    itens:function(){return R.itens.map(function(id){var b=bonusPor(id);return {id:b.id,nome:b.nome,curto:b.curto,desc:b.desc,carta:b.carta||null,cor:RAR_COR[b.r]}})},
    gastaItem:function(i){R.itens.splice(i,1);salvaRun()},
    rolext:function(){return M&&M.rolext?{usado:!!R.rext}:null},
    bencaos:function(){return R.relics.map(function(id){var b=bonusPor(id);return {nome:b.nome,desc:b.desc,cor:RAR_COR[b.r]}})},
    usaRext:function(){R.rext=true;salvaRun()},
    perso:function(){var id=R.perso||"capivara";return {id:id,curto:({capivara:"Calma",tamandua:"Língua",arara:"Olho vivo",lobo:"Notívago",onca:"Rainha"})[id]||"Bênçãos"}}
  };
}
function fimDuelo(res){''')
open(p, 'w', encoding='utf-8').write(s)
print('ok')
