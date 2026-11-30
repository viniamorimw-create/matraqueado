import re,sys,json
AJ=json.loads(sys.argv[1])   # {"x2_general":0.4,"gen75":0.4,"azul":0.6,"verm":[...]/escala,"meta":[...]}
p='/home/claude/bozo/Matraqueado-antes-x1.html'
s=open('/home/claude/bozo/antes-ajustes.html',encoding='utf-8').read()
def r1(a,c):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,c)
def escala(k,f,nota):
    global s
    m=re.search(r'(\n  '+k+r':)\[([0-9.,]+)\]([^\n]*)',s);assert m,k
    v=[round(float(x)*f,1) for x in m.group(2).split(',')]
    s=s[:m.start()]+m.group(1)+'['+','.join('%g'%x for x in v)+'],'+nota+s[m.end():]
escala('x2_general',AJ['x2_general'],'   // reduzido após o teste de balanceamento: rende raramente, pesava demais na meta')
escala('gen75',AJ['gen75'],'   // idem')
escala('azul',AJ['azul'],'   // medido por simulação (fase 8)')
escala('verm',AJ['verm'],'   // medido por simulação (fase 8), já com o 1 valendo 1 ou 6')
# dado vermelho: o 1 passa a valer 1 ou 6, o que render mais
r1('''function pontos(cat,d,boca){
  var c=[0,0,0,0,0,0,0],i,m=M,v=0;
  if(m&&m.verm!=null&&d[m.verm]===1){d=d.slice();d[m.verm]=6}   // dado vermelho: 1 vale como 6
''','''// dado vermelho: quando cai 1, vale 1 ou 6, o que render mais naquela casa
function pontos(cat,d,boca){
  var v=pontosBase(cat,d,boca),d2;
  if(M&&M.verm!=null&&d[M.verm]===1){d2=d.slice();d2[M.verm]=6;v=Math.max(v,pontosBase(cat,d2,boca))}
  return v;
}
function pontosBase(cat,d,boca){
  var c=[0,0,0,0,0,0,0],i,m=M,v=0;
''')
r1('desc:"Um dado vermelho: se cair 1, vale como 6."','desc:"Um dado vermelho: se cair 1, vale 1 ou 6, o que render mais."')
r1('.dado.vale6::after{content:"=6";','.dado.vale6::after{content:"ou 6";')
r1('o vermelho transforma 1 em 6 e o azul completa a Seguida.','o vermelho, quando cai 1, vale 1 ou 6 (o que render mais) e o azul completa a Seguida.')
# metas: fases 1 e 2 um pouco mais altas e o chefe final mais apertado
r1('''  m*=1-COMP*custoMald();
  return Math.max(5,Math.round(m/5)*5);''','''  m*=1-COMP*custoMald();
  m*=AJ_META[R.fase-1]||1;
  return Math.max(5,Math.round(m/5)*5);''')
r1('function calcMeta(){','// ajuste fino da meta por fase, vindo do teste de balanceamento: o começo era fácil demais e o chefe final era mais fácil que a fase 9\nvar AJ_META='+json.dumps(AJ['meta'])+';\nfunction calcMeta(){')
open(p,'w',encoding='utf-8').write(s)
print('ok')
