# tela inicial: tira o logo antigo (some e deixa aparecer o tijolo da página) e põe o logo novo, maior
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
T=np.array(Image.open('inicio/topo_orig.png').convert('RGBA')).astype(float)
H0,W,_=T.shape;H=H0+130
C=np.zeros((H,W,4));C[:H0]=T
rgb=T[...,:3];mx=rgb.max(2);lum=rgb@[.3,.5,.2]
yy,xx=np.mgrid[0:H0,0:W]
caixa=(xx>=135)&(xx<=700)&(yy>=100)
velho=caixa&((mx>115)|(lum<22))
velho=ndimage.binary_closing(velho,iterations=4);velho=ndimage.binary_fill_holes(velho)
velho=ndimage.binary_dilation(velho,iterations=5)&caixa
m=np.array(Image.fromarray((velho*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4))).astype(float)/255
C[:H0,:,3]*=1-m
base=Image.fromarray(C.clip(0,255).astype(np.uint8),'RGBA')
L=Image.open('/tmp/logo/logo_kat4_completa.png').convert('RGBA')
hh=470;ww=round(L.width*hh/L.height)
p=L.resize((ww//2,hh//2),Image.LANCZOS);a=np.array(p);a[...,3]=np.where(a[...,3]>128,255,0)
p=Image.fromarray(a).resize((ww//2*2,hh//2*2),Image.NEAREST)
x=(W-p.width)//2;y=H-p.height-4
sh=Image.new('RGBA',base.size,(0,0,0,0));sh.paste((10,0,0,140),(x+4,y+6),p.split()[3]);sh=sh.filter(ImageFilter.GaussianBlur(5))
base=Image.alpha_composite(base,sh);base.alpha_composite(p,(x,y))
base.save('inicio/topo.png');print(base.size,p.size,x,y)
