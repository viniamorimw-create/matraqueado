# mapa: o ícone da fase atual pulsa junto com o título do painel
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
css='''
@keyframes mpPulso{0%,100%{transform:scale(1);filter:drop-shadow(0 0 3px #ffd23e)}50%{transform:scale(1.14);filter:drop-shadow(0 0 7px #ffd23e) brightness(1.12)}}
@keyframes mpPulsoT{0%,100%{transform:scale(1);text-shadow:none}50%{transform:scale(1.07);text-shadow:0 0 8px rgba(255,210,62,.75)}}
.mapa .mp.ag{animation:mpPulso 1.2s ease-in-out infinite;z-index:1}
.pn:has(.mapa)>h2{display:block;animation:mpPulsoT 1.2s ease-in-out infinite;transform-origin:center}
'''
i=s.index('</style>');s=s[:i]+css+s[i:]
s=s.replace("rodadas · bomba <b>","rodadas · pressão <b>")
open(p,'w',encoding='utf-8').write(s);print('ok pulso')
