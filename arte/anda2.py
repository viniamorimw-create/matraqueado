# Folha dos figurantes (8 colunas): 6 quadros andando para a direita + 2 de frente (olhando / reagindo) para assistir aos duelos.
# Linhas: 0 vira-lata (Rival 1), 1 coruja (Chefe 1), 2 guaxinim (Rival 2), 3 lontra garçom, 4 raposa, 5 jabuti.
import numpy as np, base64, io
from PIL import Image
from corta import reduz
K=2          # densidade: a folha tem o dobro de pixels e é desenhada no tamanho de antes (cena em 2x)
H=34*K
def carrega(src):
    A=np.array(Image.open(src).convert('RGB')).astype(int);return A,((A[:,:,0]-A[:,:,1])>70)&((A[:,:,2]-A[:,:,1])>70)
def rec(A,M,y0,y1,x0,x1):return A[y0:y1,x0:x1],M[y0:y1,x0:x1]
def quadro(A,M,y0,y1,x0,x1,esc):
    r,m=rec(A,M,y0,y1,x0,x1);return reduz(r,m,max(1,round((x1-x0)*esc)))
linhas=[]
# rivais: 6 de caminhada + o quadro em pé de frente (da sentada) nas colunas 6 e 7
R=[('in/rival1_cao2.png',[(114,254),(360,518),(602,765),(836,989),(1048,1220),(1310,1456)],(318,654),(383,537),(652,997)),
   ('in/chefe1_coruja.png',[(51,207),(299,487),(546,712),(792,975),(1051,1246),(1310,1470)],(306,624),(298,474),(624,1013)),
   ('in/rival2_guaxinim.png',[(47,206),(284,471),(528,719),(784,963),(1033,1217),(1298,1473)],(305,617),(325,537),(617,1007))]
for src,anda,ar,fr,frr in R:
    A,M=carrega(src);e=H/(ar[1]-ar[0])
    q=[quadro(A,M,ar[0],ar[1],a-6,b+6,e) for a,b in anda]
    ef=H/(frr[1]-frr[0]);f=quadro(A,M,frr[0],frr[1],fr[0]-6,fr[1]+6,ef*1.0)
    linhas.append(q+[f,f])
# figurantes novos: 3 linhas x 8 quadros (todas na mesma escala da folha: o jabuti fica naturalmente mais baixo)
A,M=carrega('in/passantes_bichos.png')
P=[((8,316),[13,226,431,634,838,1047,1225,1372,1536]),
   ((340,670),[16,208,412,615,818,1025,1208,1370,1525]),
   ((700,996),[10,205,407,607,808,1004,1192,1359,1536])]
e=H/(316-8)
for (y0,y1),xs in P:
    linhas.append([quadro(A,M,y0,y1,xs[i],xs[i+1],e) for i in range(8)])
FW=max(f.shape[1] for l in linhas for f in l)+2;FH=max(f.shape[0] for l in linhas for f in l)
FW+=FW%2;FH+=FH%2
fol=np.zeros((FH*6,FW*8,4),np.uint8)
for j,l in enumerate(linhas):
    for i,f in enumerate(l):
        h,w=f.shape[:2];x=i*FW+(FW-w)//2;y=j*FH+FH-h;fol[y:y+h,x:x+w]=f
ESC=0.78     # escurece um pouco: ficam no fundo do salão, atrás do adversário
fol[...,:3]=(fol[...,:3].astype(float)*ESC).astype(np.uint8)
im=Image.fromarray(fol);im.save('andando_sheet8.png')
b=io.BytesIO();im.save(b,'PNG',optimize=True)
open('/home/claude/x1/andando_arte.js','w').write('// figurantes (arte do ChatGPT): 6 linhas x 8 quadros de %dx%d; colunas 0-5 andando para a direita, 6 olhando de frente, 7 reagindo.\n// linhas: 0 vira-lata (Rival 1), 1 coruja (Chefe 1), 2 guaxinim (Rival 2), 3 lontra garçom, 4 raposa, 5 jabuti; gerado em /home/claude/arte/anda2.py\nandCarrega("data:image/png;base64,%s",%d,%d,%d);\n'%(FW//K,FH//K,base64.b64encode(b.getvalue()).decode(),FW//K,FH//K,K))
bg=Image.new('RGBA',(FW*8*3,FH*6*3),(40,20,20,255));bg.alpha_composite(im.resize((FW*8*3,FH*6*3),Image.NEAREST));bg.save('passantes/v_passantes.png')
print('quadro',FW,FH)
