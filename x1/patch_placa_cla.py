# clássico: placa do jogador (nome + ficha + pontos) maior e centralizada; botão Noitada centralizado
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
css='''
body.surv.classico #placas .placa.vez{gap:12px!important;padding:0 6px 2px!important;justify-content:center!important}
body.surv.classico #placas .placa.vez>span{height:27px!important;font-size:19px!important;padding:0 12px!important;margin:0 0 0 38px!important}
body.surv.classico #placas .placa.vez>span::before{left:-38px!important;width:30px!important;height:30px!important;margin-top:-15px!important}
body.surv.classico #placas .placa.vez b{font-size:36px!important;line-height:1!important}
#inicio #ini-survival>.ini-txt{justify-content:center!important}
#nt-l2:empty{display:none!important}
'''
i=s.index('</style>');s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s);print('ok placa cla')
