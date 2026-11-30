s=open('base.html',encoding='utf-8').read()
a="<b>'+(p||\"riscar\")+'</b></button>"
assert s.count(a)==1,s.count(a)
s=s.replace(a,"<b>'+(p||\"×\")+'</b></button>")
a='.casa.pode.x b{font-size:12px;color:#8a7350}'
assert s.count(a)==1
s=s.replace(a,'.casa.pode.x b{color:#a08a62}')
open('base.html','w',encoding='utf-8').write(s)
core=open('x1core.js',encoding='utf-8').read().replace('if(typeof module!=="undefined")module.exports=X1;\n','')
s=s.replace('/*CORE*/',core).replace('/*FONTES*/',open('fontes.css',encoding='utf-8').read())
open('Matraqueado-X1-prototipo.html','w',encoding='utf-8').write(s)
import re
js=re.findall(r'<script>(.*?)</script>',s,re.S);open('a.js','w').write(js[0]);open('b.js','w').write(js[1])
print("ok",s.count('"×"'),s.count('riscar'))
