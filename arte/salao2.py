# Salão novo (arte do ChatGPT, sem balcão nem personagens) em 2x: 390 de largura, desenhado em 195 na cena.
from PIL import Image, ImageEnhance
import numpy as np, base64, io
im=Image.open('in/salao2.png').convert('RGB');W,H=im.size
w2=390;h2=round(H*w2/W)
sm=im.resize((w2,h2),Image.BOX)
a=np.array(sm).astype(float)*.82          # um pouco mais escuro: o adversário e o balcão ficam na frente
sm=ImageEnhance.Sharpness(Image.fromarray(a.clip(0,255).astype(np.uint8))).enhance(1.4)
sm.save('salao2_390.png');b=io.BytesIO();sm.save(b,'PNG',optimize=True)
open('/home/claude/x1/fundo_arte.js','w').write('// salão do bar ao fundo (arte do ChatGPT, 390x%d = 2x da cena, escurecida); gerado em /home/claude/arte/salao2.py\nfundoCarrega("data:image/png;base64,%s");\n'%(h2,base64.b64encode(b.getvalue()).decode()))
print(sm.size,len(b.getvalue()))
