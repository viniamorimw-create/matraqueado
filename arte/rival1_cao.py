# Rival 1 vira-lata (folha do ChatGPT, palito corrigido): bustos do duelo, chegada (anda + senta) e passante do salão.
import numpy as np, base64, io, json
from PIL import Image
from corta import reduz
A=np.array(Image.open('rival1/rival1_cao_fix.png').convert('RGB')).astype(int)
MAG=((A[:,:,0]-A[:,:,1])>70)&((A[:,:,2]-A[:,:,1])>70)
def b64(im):
    b=io.BytesIO();im.save(b,'PNG',optimize=True);return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
def recorte(y0,y1,cx,w,espelha=False):
    x0=cx-w//2;r=A[y0:y1,x0:x0+w];m=MAG[y0:y1,x0:x0+w]
    if espelha:r=r[:,::-1];m=m[:,::-1]
    return r,m
# 1) bustos: neutro, confiante, nervoso, chamuscado, vitória -> quadros do jogo:
#    0 normal, 1 piscada (sem quadro próprio: neutro), 2 bravo (atrás no placar: nervoso), 3 calmo (na frente: confiante),
#    4 tenso (nervoso), 5 chamuscado, 6 vitória
bx=[(54,333),(357,624),(646,900),(921,1187),(1211,1475)];W=max(b-a for a,b in bx)+6
BW=56
bus=[reduz(*recorte(15,307,(a+b)//2,W),BW) for a,b in bx]
ordem=[0,0,2,1,2,3,4]
BH=bus[0].shape[0]
fb=np.zeros((BH,BW*7,4),np.uint8)
for k,i in enumerate(ordem):fb[:,k*BW:(k+1)*BW]=bus[i]
Image.fromarray(fb).save('rival1/bustos.png')
# 2) chegada: anda (6 quadros, espelhados: no duelo ele vem da direita para a esquerda) e senta (3 quadros)
anda=[(113,248),(358,520),(604,766),(835,988),(1046,1212),(1278,1417)];ar=(318,654)
HW=None;CW=max(b-a for a,b in anda)+10
K=BW/W*2.2;HW=round((ar[1]-ar[0])*K)
fw=[reduz(*recorte(ar[0],ar[1],(a+b)//2,CW,True),round(CW*HW/(ar[1]-ar[0]))) for a,b in anda]
senta=[(383,537),(681,839),(983,1149)];sr=(650,997)
fs=[reduz(*recorte(sr[0],sr[1],(a+b)//2,b-a+10),round((b-a+10)*K)) for a,b in senta]
W1=max(f.shape[1] for f in fw);H1=max(f.shape[0] for f in fw);W2=max(f.shape[1] for f in fs);H2=max(f.shape[0] for f in fs)
sheet=np.zeros((H1+H2,max(W1*6,W2*3),4),np.uint8)
for i,f in enumerate(fw):sheet[H1-f.shape[0]:H1,i*W1:i*W1+f.shape[1]]=f
topo3=656;dy=round(2-3-(topo3-sr[0])*K)          # a cabeça do quadro sentado bate com a do busto
meta=[]
for i,f in enumerate(fs):
    sheet[H1:H1+f.shape[0],i*W2:i*W2+f.shape[1]]=f
    meta.append([i*W2,H1,f.shape[1],f.shape[0],round(97-f.shape[1]/2),dy])
ch=Image.fromarray(sheet);cfg={"aw":W1,"ah":H1,"senta":meta}
# 3) passante do salão (linha 0 da folha de figurantes, 38x36 por quadro, andando para a direita, sem espelhar)
fol=np.array(Image.open('andando_sheet.png').convert('RGBA'));FW,FH=fol.shape[1]//6,fol.shape[0]//6
fol[0:FH]=0
for i,(a,b) in enumerate(anda):
    f=reduz(*recorte(ar[0],ar[1],(a+b)//2,CW),round(CW*34/(ar[1]-ar[0])))
    h,w=f.shape[:2];x=i*FW+(FW-w)//2;y=FH-h
    fol[y:FH,x:x+w]=f
Image.fromarray(fol).save('andando_sheet.png')
X='/home/claude/x1/'
s=open(X+'rivais_arte.js').read();i=s.find('sprCarrega(0,');j=s.find(');',i)+2
s=s[:i]+'sprCarrega(0,"'+b64(Image.fromarray(fb))+'",%d,%d);'%(BW,BH)+s[j:];open(X+'rivais_arte.js','w').write(s)
open(X+'chega_arte.js','w').write('// chegada do Rival 1 (vira-lata, arte do ChatGPT): caminhada para a esquerda e sentada; gerado em /home/claude/arte/rival1_cao.py\nchegaCarrega(0,"'+b64(ch)[22:].join(['data:image/png;base64,',''])+'",'+json.dumps(cfg)+');\n')
s=open(X+'andando_arte.js').read();i=s.find('andCarrega("');j=s.find('",',i)
s=s[:i]+'andCarrega("'+b64(Image.fromarray(fol))+s[j:];open(X+'andando_arte.js','w').write(s)
print('busto',BW,BH,'chega',cfg)
# prévia
v=Image.new('RGBA',(max(fb.shape[1],sheet.shape[1],fol.shape[1])*5,(BH+sheet.shape[0]+FH)*5+20),(40,20,20,255))
v.alpha_composite(Image.fromarray(fb).resize((fb.shape[1]*5,BH*5),Image.NEAREST),(0,0))
v.alpha_composite(ch.resize((sheet.shape[1]*5,sheet.shape[0]*5),Image.NEAREST),(0,BH*5+10))
v.alpha_composite(Image.fromarray(fol[:FH]).resize((fol.shape[1]*5,FH*5),Image.NEAREST),(0,(BH+sheet.shape[0])*5+20))
v.save('rival1/v_todos.png')
