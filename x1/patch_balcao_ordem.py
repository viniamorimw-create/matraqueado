# Balcão em ordem de preço (próximo nível), do mais barato ao mais caro; itens no máximo vão para o fim
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
a='$("bc-lista").innerHTML=UPG.map(function(u){\n    var n=d.nv[u.id]|0,max=u.preco.length,pr=u.preco[n],pips="";'
assert s.count(a)==1
s=s.replace(a,'$("bc-lista").innerHTML=UPG.slice().sort(function(a,b){var pa=a.preco[d.nv[a.id]|0],pb=b.preco[d.nv[b.id]|0];return (pa==null?1e9:pa)-(pb==null?1e9:pb)}).map(function(u){\n    var n=d.nv[u.id]|0,max=u.preco.length,pr=u.preco[n],pips="";')
open(p,'w',encoding='utf-8').write(s);print('ok balcao ordem')
