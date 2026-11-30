# seleção da Noitada: sem campo de nome; botão Balcão maior, acima do palco
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
css='''
.ps-perfil label[for="ps-nomej"],#ps-nomej{display:none!important}
.ps-perfil{display:flex!important;align-items:center!important;justify-content:space-between!important;gap:12px!important;padding:6px 10px!important}
#perso .ps-perfil .ps-fichas.ps-fichas{font-size:26px!important}
.ps-perfil .ps-fichas i{width:26px!important;height:26px!important}
#perso .ps-perfil #ps-balcao#ps-balcao.rolar{flex:0 0 58%!important;max-width:none!important;width:58%!important;min-height:52px!important;height:52px!important;font-size:24px!important;letter-spacing:2px!important;padding:0!important;display:flex!important;align-items:center!important;justify-content:center!important;text-align:center!important}
'''
i=s.index('</style>');s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s);print('ok ps perfil')
