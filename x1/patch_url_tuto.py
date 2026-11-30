# abrir o tutorial direto pelo link (?tutorial ou #tutorial) — usado pela abertura
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
js='<script>addEventListener("load",function(){if(/[?&#]tutorial\\b/.test(location.search+location.hash)){setTimeout(function(){var b=document.getElementById("ini-tuto");if(b)b.click()},300)}});</script>'
k=s.rindex('</body>');s=s[:k]+js+s[k:]
open(p,'w',encoding='utf-8').write(s);print('ok url tuto')
