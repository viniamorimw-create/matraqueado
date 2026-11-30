# Gera a arte de um adversário a partir de uma folha do ChatGPT (fundo magenta):
# bustos do duelo (7 quadros), chegada (anda + senta) e linha de passante do salão.
import numpy as np, base64, io, json
from PIL import Image
from corta import reduz
def b64(im):
    b=io.BytesIO();im.save(b,'PNG',optimize=True);return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
def gera(src,look,linha_passante,bustos,by,ordem,anda,ar,senta,sr,topo_senta,razao,saida,nome):
    A=np.array(Image.open(src).convert('RGB')).astype(int)
    MAG=((A[:,:,0]-A[:,:,1])>70)&((A[:,:,2]-A[:,:,1])>70)
    def rec(y0,y1,x0,x1,W,esp=False):          # recorte [x0,x1) centrado numa largura W (fora do recorte = fundo)
        r=np.zeros((y1-y0,W,3),int);m=np.ones((y1-y0,W),bool);o=(W-(x1-x0))//2
        r[:,o:o+x1-x0]=A[y0:y1,x0:x1];m[:,o:o+x1-x0]=MAG[y0:y1,x0:x1]
        if esp:r=r[:,::-1];m=m[:,::-1]
        return r,m
    W=max(b-a for a,b in bustos)+6;BW=56
    bus=[reduz(*rec(by[0],by[1],a,b,W),BW) for a,b in bustos];BH=bus[0].shape[0]
    fb=np.zeros((BH,BW*7,4),np.uint8)
    for k,i in enumerate(ordem):fb[:,k*BW:(k+1)*BW]=bus[i]
    K=BW/W*razao;HW=round((ar[1]-ar[0])*K);CW=max(b-a for a,b in anda)+10
    fw=[reduz(*rec(ar[0],ar[1],a,b,CW,False),round(CW*HW/(ar[1]-ar[0]))) for a,b in anda]
    fs=[reduz(*rec(sr[0],sr[1],a,b,b-a+10),round((b-a+10)*K)) for a,b in senta]
    W1=max(f.shape[1] for f in fw);H1=max(f.shape[0] for f in fw);W2=max(f.shape[1] for f in fs);H2=max(f.shape[0] for f in fs)
    sh=np.zeros((H1+H2,max(W1*6,W2*3),4),np.uint8)
    for i,f in enumerate(fw):sh[H1-f.shape[0]:H1,i*W1:i*W1+f.shape[1]]=f
    dy=round(2-3-(topo_senta-sr[0])*K);meta=[]
    for i,f in enumerate(fs):
        sh[H1:H1+f.shape[0],i*W2:i*W2+f.shape[1]]=f
        meta.append([i*W2,H1,f.shape[1],f.shape[0],round(97-f.shape[1]/2),dy])
    cfg={"aw":W1,"ah":H1,"senta":meta}
    if linha_passante is not None:
     fol=np.array(Image.open('andando_sheet.png').convert('RGBA'));FW,FH=fol.shape[1]//6,fol.shape[0]//6
     y0=linha_passante*FH;fol[y0:y0+FH]=0
     for i,(a,b) in enumerate(anda):
         f=reduz(*rec(ar[0],ar[1],a,b,CW),round(CW*34/(ar[1]-ar[0])));h,w=f.shape[:2];x=i*FW+(FW-w)//2
         fol[y0+FH-h:y0+FH,x:x+w]=f
     Image.fromarray(fol).save('andando_sheet.png')
    X='/home/claude/x1/'
    s=open(X+'rivais_arte.js').read();novo='sprCarrega(%d,"%s",%d,%d);'%(look,b64(Image.fromarray(fb)),BW,BH)
    i=s.find('sprCarrega(%d,'%look)
    s=(s[:i]+novo+s[s.find(');',i)+2:]) if i>=0 else s.rstrip('\n')+'\n'+novo+'\n'
    open(X+'rivais_arte.js','w').write(s)
    s=open(X+'chega_arte.js').read();novo='chegaCarrega(%d,"%s",%s);'%(look,b64(Image.fromarray(sh)),json.dumps(cfg))
    i=s.find('chegaCarrega(%d,'%look)
    s=(s[:i]+novo+s[s.find(');',i)+2:]) if i>=0 else s.rstrip('\n')+'\n// chegada de '+nome+'\n'+novo+'\n'
    open(X+'chega_arte.js','w').write(s)
    if linha_passante is not None:
        s=open(X+'andando_arte.js').read();i=s.find('andCarrega("');j=s.find('",',i)
        open(X+'andando_arte.js','w').write(s[:i]+'andCarrega("'+b64(Image.fromarray(fol))+s[j:])
    if linha_passante is None:fol=np.zeros((1,1,4),np.uint8);FH=1;y0=0
    v=Image.new('RGBA',(max(fb.shape[1],sh.shape[1],fol.shape[1])*4,(BH+sh.shape[0]+FH)*4+20),(40,20,20,255))
    v.alpha_composite(Image.fromarray(fb).resize((fb.shape[1]*4,BH*4),Image.NEAREST),(0,0))
    v.alpha_composite(Image.fromarray(sh).resize((sh.shape[1]*4,sh.shape[0]*4),Image.NEAREST),(0,BH*4+10))
    v.alpha_composite(Image.fromarray(fol[y0:y0+FH]).resize((fol.shape[1]*4,FH*4),Image.NEAREST),(0,(BH+sh.shape[0])*4+20))
    v.save(saida);print(nome,'busto',BW,BH,'chega',cfg)
