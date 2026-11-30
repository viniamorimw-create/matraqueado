from PIL import Image
import numpy as np,base64,io,json,math
a=np.array(Image.open('ref.png').convert('RGB')).astype(float);H,W,_=a.shape
r,g,b=a[:,:,0],a[:,:,1],a[:,:,2]
magl=(g<70)&(r>70)&(b>70)&(np.abs(r-b)<70)&(np.minimum(r,b)-g>60)
alpha=np.where(magl,np.clip(1-np.minimum(r,b)/235,0,1)*255,255)
rgb=np.where(magl[...,None],0,a)
rgba=np.dstack([rgb,alpha]).astype('uint8')
cw,ch=W/4,H/4;fr=[]
TH={0:0,1:345,2:325,3:305,4:90,5:70,6:50,7:25,8:180,9:195,10:215,11:235,12:270,13:280,14:300,15:320}
for j in range(4):
  for i in range(4):
    c=rgba[int(j*ch):int((j+1)*ch),int(i*cw):int((i+1)*cw)].copy()
    solid=c[:,:,3]>200;ys,xs=np.where(solid);cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2
    # tampa: pixels dourados claros perto da ponta do gargalo
    th=math.radians(TH[j*4+i]);d=np.array([math.cos(th),-math.sin(th)*.55])
    pr=(xs-cx)*d[0]+(ys-cy)*d[1];tip=pr.max()
    op=c.copy();Y,X=np.mgrid[0:c.shape[0],0:c.shape[1]]
    P=(X-cx)*d[0]+(Y-cy)*d[1];R,G,B=c[:,:,0].astype(int),c[:,:,1].astype(int),c[:,:,2].astype(int)
    perto=P>tip-40
    ouro=perto&(R>150)&(G>95)&(B<120)&(R-B>60)
    ouro|=perto&(P>tip-14)&(c[:,:,3]>200)   # aro da tampa na ponta
    op[ouro,3]=0
    # boca aberta: anel escuro onde ficava a tampa (só nos quadros de frente/perto)
    ys2,xs2=np.where(ouro)
    if len(ys2):
        mx,my=xs2.mean(),ys2.mean();rr=max(4,min(np.ptp(xs2),np.ptp(ys2))*0.35)
        m=((X-mx)**2+((Y-my)*1.3)**2<rr**2)&ouro
        op[m]=[40,18,8,255]
    al=c[:,:,3]>10;ys3,xs3=np.where(al);x0,x1,y0,y1=xs3.min(),xs3.max()+1,ys3.min(),ys3.max()+1
    fr.append((c[y0:y1,x0:x1],op[y0:y1,x0:x1],cx-x0,cy-y0))
lst=[(TH[k],k,False) for k in TH]+[(110,5,True),(130,6,True),(155,7,True),(260,13,True),(240,14,True)]
S=0.17;O=[];prev=[]
def enc(arr,fl):
    im=Image.fromarray(arr,'RGBA')
    if fl:im=im.transpose(Image.FLIP_LEFT_RIGHT)
    im=im.resize((max(1,round(im.width*S)),max(1,round(im.height*S))),Image.LANCZOS)
    a2=np.array(im);a2[:,:,3]=np.where(a2[:,:,3]>110,np.where(a2[:,:,3]>230,255,a2[:,:,3]),0);im=Image.fromarray(a2,'RGBA')
    b=io.BytesIO();im.save(b,'PNG');return im,'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
for th,k,fl in sorted(lst):
    c,op,cx,cy=fr[k]
    if fl:cx=c.shape[1]-cx
    im,s1=enc(c,fl);im2,s2=enc(op,fl)
    O.append({'th':th,'src':s1,'open':s2,'w':im.width,'h':im.height,'cx':cx*S,'cy':cy*S});prev.append((im,im2))
json.dump(O,open('/home/claude/x1/garrafa3d.json','w'))
print(sum(len(o['src'])+len(o['open']) for o in O)//1000)
c=Image.new('RGBA',(21*52,100),(90,40,20,255))
for n,(i1,i2) in enumerate(prev):c.alpha_composite(i1,(n*52+2,4));c.alpha_composite(i2,(n*52+2,52))
c.resize((c.width*2,c.height*2),Image.NEAREST).save('/tmp/g3d.png')
