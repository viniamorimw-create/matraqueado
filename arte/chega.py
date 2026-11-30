# chegada do Rival 1: caminhada de perfil (6 quadros, 60 px de altura) e sentada de frente (quadros 2-4, na escala do sprite sentado)
from PIL import Image
import numpy as np, base64, io, json
from corta import reduz
a=np.array(Image.open('in/r1_chega.png').convert('RGB')).astype(int)
mag=((a[:,:,0]-a[:,:,1])>70)&((a[:,:,2]-a[:,:,1])>70)
anda=[(25,232),(301,501),(567,740),(827,986),(1078,1266),(1345,1511)];ar=(49,458)
senta=[(477,695),(838,1074),(1203,1442)];sr=(535,935)
HW=60;CW=max(c1-c0 for c0,c1 in anda)+10
fw=[]
for c0,c1 in anda:
    cx=(c0+c1)//2;x0=cx-CW//2;x1=x0+CW
    rgb=a[ar[0]:ar[1]+1,x0:x1];m=mag[ar[0]:ar[1]+1,x0:x1]
    fw.append(reduz(rgb,m,round(CW*HW/(ar[1]-ar[0]+1))))
K=.235;fs=[]
for c0,c1 in senta:
    rgb=a[sr[0]:sr[1]+1,c0-4:c1+5];m=mag[sr[0]:sr[1]+1,c0-4:c1+5]
    fs.append(reduz(rgb,m,round((c1-c0+9)*K)))
W1=max(f.shape[1] for f in fw);H1=max(f.shape[0] for f in fw);W2=max(f.shape[1] for f in fs);H2=max(f.shape[0] for f in fs)
sheet=np.zeros((H1+H2,max(W1*6,W2*3),4),np.uint8)
for i,f in enumerate(fw):sheet[H1-f.shape[0]:H1,i*W1:i*W1+f.shape[1]]=f
meta=[]
for i,f in enumerate(fs):
    sheet[H1:H1+f.shape[0],i*W2:i*W2+f.shape[1]]=f
    meta.append([i*W2,H1,f.shape[1],f.shape[0],round(97-f.shape[1]/2),round(4+(sr[0]-618)*K)])
im=Image.fromarray(sheet);b=io.BytesIO();im.save(b,'PNG',optimize=True)
cfg={"aw":W1,"ah":H1,"senta":meta}
open('/home/claude/x1/chega_arte.js','w').write('// chegada do Rival 1 (arte do ChatGPT): caminhada para a esquerda e sentada; gerado em /home/claude/arte/chega.py\nchegaCarrega(0,"data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()+'",'+json.dumps(cfg)+');\n')
big=im.resize((im.size[0]*5,im.size[1]*5),Image.NEAREST);bg=Image.new('RGBA',big.size,(40,20,20,255));bg.alpha_composite(big);bg.save('v_chega.png')
print(cfg)
