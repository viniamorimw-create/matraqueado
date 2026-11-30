# Mão leve: só age com 2+ dados guardados e rouba um deles ao acaso (antes pegava sempre o maior, e 1 dado de isca anulava o poder)
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
a='var melhor=-1;for(var i=0;i<5;i++)if(J.guard[i]&&(melhor<0||J.dados[i]>J.dados[melhor]))melhor=i;\n  if(melhor<0)return;'
assert s.count(a)==1,'alvo'
s=s.replace(a,'var gs=[];for(var i=0;i<5;i++)if(J.guard[i])gs.push(i);\n  if(gs.length<2)return;   // isca de 1 dado não gasta o poder: ele espera\n  var melhor=gs[Math.floor(Math.random()*gs.length)];')
a='no primeiro lance com dados guardados, ele rouba o melhor dado guardado e ele volta a rolar.'
assert s.count(a)>=1
s=s.replace(a,'no primeiro lance com 2 ou mais dados guardados, ele rouba um deles ao acaso e o dado volta a rolar.')
open(p,'w',encoding='utf-8').write(s);print('ok ladrao')
