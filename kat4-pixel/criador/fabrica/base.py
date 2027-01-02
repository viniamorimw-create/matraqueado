import json,os
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
W,H=115,146
B2=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
LIN=10   # linhas da folha: 0-3 andar, 4 parado, 5 sentado, 6-9 correr (frente, costas, direita, esquerda)
def anda(r): return r<4 or r>5
def corre(r): return r>5
def cells():
    for r in range(LIN):
        for c in range(8 if anda(r) else 4): yield r,c
def viste(r,c): return 'fcde'[r%6] if anda(r) else 'fcde'[c]
def par(r,c): return (r-1,c) if anda(r) else (r,2)   # quadro da direita que, espelhado, vira o da esquerda
OUT=(18,7,9)
hx=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5))
R={k:[hx(c) for c in v.split()] for k,v in {
 'pelo':'#3d1f18 #552c20 #6b3a29 #844b30 #9d613e','claro':'#a68a70 #cdb090 #e8d0b0 #faeedd','mancha':'#1f1413 #33211d #4a302a #63423a',
 'olho':'#1d3f67 #3f7fb1 #8cc8e9','rosa':'#8f4b48 #b96c66 #d98c84',
 'tecido':'#4a1420 #6d1c28 #8f2a31 #b23c3c #cf5a4c','tecido2':'#8d7a63 #b5a183 #d8c6a2 #f0e4c6','couro':'#2b1712 #47281d #653a28 #865235 #a9744c','metal':'#8b5a1d #d0a141 #f2d27c'}.items()}
