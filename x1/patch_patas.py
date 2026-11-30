# mão da jogada: pata do personagem (arte), no lugar da mão desenhada por código
import json
P='/home/claude/bozo/Matraqueado.html'
s=open(P,encoding='utf-8').read()
A=json.load(open('/home/claude/x1/patas_arte.json'))
def r1(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
r1("  P.mao=acelera((t-p.maoSai)/T.maoSai);\n  return P;","  P.mao=acelera((t-p.maoSai)/T.maoSai);P.aberta=1;\n  return P;")
r1("if(P.mao<1){c.save();c.scale(4,4);pintaMao(c,Math.round(P.mao*44));c.restore()}",
   "if(P.mao<1){c.save();c.scale(4,4);if(!pintaPataPerso(c,Math.round(P.mao*44),P.aberta))pintaMao(c,Math.round(P.mao*44));c.restore()}")
js='''
var PATAS_ARTE=%s,PATAS_IMG={};
Object.keys(PATAS_ARTE).forEach(function(k){PATAS_IMG[k]=PATAS_ARTE[k].map(function(a){var im=new Image();im.src=a.src;return im})});
function pintaPataPerso(c,d,aberta){
  var id=(typeof R!=="undefined"&&R&&R.perso)||(function(){try{return localStorage.getItem("matraq-perso-ult")}catch(e){return null}})()||"capivara";
  var q=PATAS_IMG[id]||PATAS_IMG.capivara,a=PATAS_ARTE[id]||PATAS_ARTE.capivara,k=aberta?1:0,im=q[k],m=a[k];
  if(!im||!im.complete||!im.naturalWidth)return false;
  var w=m.w/4,h=m.h/4,fx=w-h*.55,fy=h*.5;     // centro do punho dentro do sprite
  c.save();c.imageSmoothingEnabled=false;c.translate(39-d,40+d);c.rotate(-.72);c.drawImage(im,-fx,-fy,w,h);c.restore();
  return true}
'''%json.dumps(A)
r1("function pintaMao(c,d){",js+"\nfunction pintaMao(c,d){")
# lembra o último personagem escolhido (para o modo clássico)
if 'function novaRunCom(' in s:
    i=s.index('function novaRunCom(');j=s.index('{',i)+1
    s=s[:j]+'try{if(arguments[0])localStorage.setItem("matraq-perso-ult",arguments[0])}catch(e){}'+s[j:]
open(P,'w',encoding='utf-8').write(s);print('ok')
