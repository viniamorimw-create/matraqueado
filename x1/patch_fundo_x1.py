# salão mais perto (fundo e figurantes ampliados) e mais gente parando para assistir o duelo
p='/home/claude/x1/base.html'
s=open(p,encoding='utf-8').read()
def r1(a,c):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,c)
Z='g.save();g.translate(97,62);g.scale(1.2,1.2);g.translate(-97,-62);'
r1("  cenaFundo(t,pisc);passantes(t,-1);cadeira();","  "+Z+"cenaFundo(t,pisc);passantes(t,-1);g.restore();cadeira();")
r1("  cenaFundo(t,pisc);\n","  "+Z+"cenaFundo(t,pisc);g.restore();\n")
r1("  passantes(t,CFG.look<3?CFG.look:-1,true);","  "+Z+"passantes(t,CFG.look<3?CFG.look:-1,true);g.restore();")
r1("st.prox=duelo?2+Math.random()*5:3+Math.random()*7;","st.prox=duelo?1.2+Math.random()*3:3+Math.random()*7;")
r1("if(PASS.length<(duelo?3:2)){","if(PASS.length<(duelo?4:2)){")
r1("if(duelo&&Math.random()<.65){","if(duelo&&Math.random()<.9){")
r1("np.fica=Math.random()<.5?2+Math.random()*2:8+Math.random()*7}","np.fica=Math.random()<.35?3+Math.random()*3:9+Math.random()*9}")
open(p,'w',encoding='utf-8').write(s);print('ok')
