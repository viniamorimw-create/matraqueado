import base64
P='/home/claude/bozo/Matraqueado.html'
s=open(P,encoding='utf-8').read()
f='data:font/woff2;base64,'+base64.b64encode(open('/tmp/fnt/x_jersey-15/package/files/jersey-15-latin-400-normal.woff2','rb').read()).decode()
ff='@font-face{font-family:"JerseyG";src:url(%s) format("woff2");size-adjust:122%%}\nhtml{font-synthesis:none}\n#ps-voltar{justify-content:center!important;text-align:center!important;gap:8px!important}\n'%f
i=s.index('</style>');s=s[:i]+ff+s[i:]
for a,b in [('--f-display:"Cinco",','--f-display:"JerseyG",'),('--f-corpo:"CincoCorpo","Digitos",','--f-corpo:"JerseyG",'),
            ('--f-display:\\"Cinco\\",','--f-display:\\"JerseyG\\",'),('--f-corpo:\\"CincoCorpo\\",\\"Digitos\\",','--f-corpo:\\"JerseyG\\",')]:
    assert s.count(a)==1,a;s=s.replace(a,b)
open(P,'w',encoding='utf-8').write(s);print('ok')
