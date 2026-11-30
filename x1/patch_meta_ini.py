# Meta: bênçãos/itens com que a noitada começa (Balcão, Onça) não encarecem mais a meta — só o que se ganha durante a noite
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
a='function poder(){var t=0,k=R.k-1;R.relics.concat(R.itens).forEach(function(id){if(PRECO[id])t+=PRECO[id][k]});return t}'
assert s.count(a)==1
s=s.replace(a,'function poder(){var t=0,k=R.k-1,ini=(R.ini||[]).slice();R.relics.concat(R.itens).forEach(function(id){var j=ini.indexOf(id);if(j>=0){ini.splice(j,1);return}if(PRECO[id])t+=PRECO[id][k]});return t}')
# grava o que veio de casa logo antes da primeira fase
a='function comecaFase('
assert s.count(a)==1
s=s.replace(a,'function marcaIni(){if(R&&!R.ini&&R.fase===1)R.ini=R.relics.concat(R.itens)}\nfunction comecaFase(',1)
import re
m=re.search(r'function comecaFase\([^)]*\)\{',s);s=s[:m.end()]+'marcaIni();'+s[m.end():]
open(p,'w',encoding='utf-8').write(s);print('ok meta ini')
