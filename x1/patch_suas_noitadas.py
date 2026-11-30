# "Suas noitadas": estatísticas e código de backup saem do Balcão e ganham botão próprio na seleção
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
# o campo de nome foi escondido: não sobrescrever o nome salvo
a='var d=lerSave();d.nome=$("ps-nomej").value.trim().slice(0,14);gravaSave(d);abreBalcao()'
assert s.count(a)==1
s=s.replace(a,'$("balcao").classList.remove("stats");abreBalcao()')
a='<div class="ps-bts"><button class="rolar px opc" id="ps-voltar"'
assert s.count(a)==1
s=s.replace(a,'<button class="px" id="ps-stats" type="button">Suas noitadas</button>'+a)
css='''
#balcao:not(.stats) .bc-caixa{display:none!important}
#balcao.stats .bc-banner,#balcao.stats .bc-topo,#balcao.stats .bc-lista{display:none!important}
#balcao.stats .col{justify-content:center}
#ps-stats{display:block;width:100%;margin:6px 0 2px;padding:7px 0;font-size:17px;letter-spacing:1px;color:#e8d3a8;background:rgba(20,6,8,.75);border:2px solid #7a5a2e;border-radius:4px;cursor:pointer}
#ps-stats:active{transform:translateY(1px)}
'''
i=s.index('</style>');s=s[:i]+css+s[i:]
a='$("bc-voltar").addEventListener("click",function(){$("balcao").hidden=true;psPerfil()});'
assert s.count(a)==1
s=s.replace(a,a+'\n$("ps-stats").addEventListener("click",function(){$("balcao").classList.add("stats");abreBalcao()});')
open(p,'w',encoding='utf-8').write(s);print('ok suas noitadas')
