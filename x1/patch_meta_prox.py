# Passou da meta: o placar mostra a próxima (prata, depois ouro)
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
assert 'function alvoOuro(' in s and 'function alvoPrata(' in s
a='e=$("fase-b");if(e)e.textContent=v+"/"+R.alvo;'
assert s.count(a)==1
s=s.replace(a,'e=$("fase-b");if(e){var mv=metaVis(v);e.textContent=v+"/"+mv.a;var lb=e.previousElementSibling;if(lb&&lb.tagName==="SPAN")lb.textContent=mv.t}')
a="<span>'+\"Meta da mesa\"+'</span><b id=\"fase-b\">'+pf+'/'+R.alvo+'</b>'"
assert s.count(a)==1,'ini'
s=s.replace(a,"<span>'+metaVis(pf).t+'</span><b id=\"fase-b\">'+pf+'/'+metaVis(pf).a+'</b>'")
a='function alvoPrata(){'
s=s.replace(a,'function metaVis(v){try{if(R&&!R.duelo&&R.alvo){if(v<R.alvo)return {a:R.alvo,t:"Meta da mesa"};var p=alvoPrata();if(v<p)return {a:p,t:"Meta prata"};return {a:alvoOuro(),t:"Meta ouro"}}}catch(e){}return {a:R?R.alvo:0,t:"Meta da mesa"}}\nfunction alvoPrata(){',1)
open(p,'w',encoding='utf-8').write(s);print('ok meta prox')
