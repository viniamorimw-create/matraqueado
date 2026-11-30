from PIL import Image, ImageEnhance
import numpy as np, sys
im=Image.open('in/salao.png').convert('RGB');W,H=im.size
s=195/W;crop=int(600-63/s)
im=im.crop((0,crop,W,H))
w2=195;h2=round(im.size[1]*s)
sm=im.resize((w2,h2),Image.BOX)
a=np.array(sm).astype(float)*float(sys.argv[1] if len(sys.argv)>1 else .8)
sm=Image.fromarray(a.clip(0,255).astype(np.uint8))
sm=ImageEnhance.Sharpness(sm).enhance(1.6)
sm.save('salao_195.png');print(sm.size,crop)
