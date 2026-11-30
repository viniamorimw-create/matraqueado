from PIL import Image
import numpy as np, json, sys
from corta import faixas, reduz
a=np.array(Image.open('in/andando.png').convert('RGB')).astype(int)
mag=((a[:,:,0]-a[:,:,1])>70)&((a[:,:,2]-a[:,:,1])>70)
fr=faixas(mag.mean(1),.995);fc=faixas(mag.mean(0),.995)
rows=[(fr[i][1]+1,fr[i+1][0]-1) for i in range(len(fr)-1)]
cols=[(fc[i][1]+1,fc[i+1][0]-1) for i in range(len(fc)-1)]
print(len(rows),"linhas",len(cols),"colunas")
CW=max(c1-c0 for c0,c1 in cols)
H=int(sys.argv[1]) if len(sys.argv)>1 else 34
out=[]
for r0,r1 in rows:
    # cada quadro: recorte centrado na coluna, mesma largura; altura da linha
    fr_=[]
    for c0,c1 in cols:
        cx=(c0+c1)//2;x0=cx-CW//2-20;x1=cx+CW//2+20
        fr_.append((a[r0:r1+1,x0:x1],mag[r0:r1+1,x0:x1]))
    hh=r1-r0+1;N=round((fr_[0][0].shape[1])*H/hh)
    out.append([reduz(rgb,m,N) for rgb,m in fr_])
fw=max(f.shape[1] for r in out for f in r);fh=max(f.shape[0] for r in out for f in r)
sheet=np.zeros((fh*len(out),fw*6,4),np.uint8)
for j,r in enumerate(out):
    for i,f in enumerate(r):
        y=j*fh+fh-f.shape[0];sheet[y:y+f.shape[0],i*fw:i*fw+f.shape[1]]=f
Image.fromarray(sheet).save('andando_sheet.png');print("quadro",fw,fh)
big=Image.fromarray(sheet).resize((fw*6*6,fh*len(out)*6),Image.NEAREST);bg=Image.new('RGBA',big.size,(40,20,20,255));bg.alpha_composite(big);bg.save('v_andando.png')
