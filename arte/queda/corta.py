from PIL import Image
import numpy as np,base64,io,json,sys
from scipy import ndimage
def faz(arq,alvoH):
    a=np.array(Image.open(arq).convert('RGB')).astype(float);H,W,_=a.shape
    r,g,b=a[:,:,0],a[:,:,1],a[:,:,2]
    mag=np.clip(((np.minimum(r,b)-g)-60)/80,0,1)
    sp=np.clip(np.minimum(r,b)-g-40,0,None);a[:,:,0]=np.clip(r-sp*.5,0,255);a[:,:,2]=np.clip(b-sp*.5,0,255)
    al=(1-mag);m=al>.3
    lab,k=ndimage.label(m);cents=ndimage.center_of_mass(m,lab,range(1,k+1))
    ys=np.where(m.any(1))[0];base=ys.max()
    areas=ndimage.sum(m,lab,range(1,k+1))
    big=[(cents[j][1],j) for j in range(k) if areas[j]>2500]
    cw=W/7;cx_fr=[]
    for i in range(7):
        js=[j for j in range(k) if areas[j]>2500 and i*cw<=cents[j][1]<(i+1)*cw]
        mm=np.isin(lab,[j+1 for j in js]);xs=np.where(mm.any(0))[0];cx_fr.append((xs.min()+xs.max())/2)
    n=len(cx_fr)
    dono=[int(np.argmin([abs(cents[j][1]-c) for c in cx_fr])) for j in range(k)]
    f0=np.isin(lab,[j+1 for j in range(k) if dono[j]==0 and areas[j]>2500])
    top0=np.where(f0.any(1))[0].min();S=alvoH/(base-top0);top=max(0,base-int((base-top0)*1.35))
    fr=[];prev=[]
    for i in range(n):
        keep=np.isin(lab,[j+1 for j in range(k) if dono[j]==i])
        keep=ndimage.binary_dilation(keep,iterations=2)&(al>.02)
        x0=int(cx_fr[i]-185);x1=x0+370;x0c,x1c=max(0,x0),min(W,x1)
        win=np.zeros((base-top+4,370,4),'uint8')
        sub=np.dstack([a,al*255*keep])[top:base+4,x0c:x1c]
        win[:,x0c-x0:x0c-x0+sub.shape[1]]=sub.astype('uint8')
        im=Image.fromarray(win,'RGBA').resize((round(370*S),round((base-top+4)*S)),Image.LANCZOS)
        b2=io.BytesIO();im.save(b2,'PNG');fr.append('data:image/png;base64,'+base64.b64encode(b2.getvalue()).decode());prev.append(im)
    return {'w':prev[0].width,'h':prev[0].height,'fr':fr},prev
out={}
allp=[]
for look,arq,h in [(4,'r4.png',59),(1,'r1.png',62),(2,'r2.png',60)]:
    d,p=faz(arq,h);out[look]=d;allp.append(p);print(look,d['w'],d['h'])
json.dump(out,open('/home/claude/x1/queda_outros.json','w'))
W=max(p[0].width for p in allp);H=max(p[0].height for p in allp)
c=Image.new('RGBA',(W*8,H*3),(60,20,20,255))
for r,p in enumerate(allp):
    for i,im in enumerate(p):c.alpha_composite(im,(i*W,r*H))
c.resize((c.width*2,c.height*2),Image.NEAREST).save('/tmp/queda3.png')
