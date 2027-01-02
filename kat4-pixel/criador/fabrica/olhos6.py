"""Olhos v6, no desenho da folha de modelo: amendoados, pálpebra de cima grossa, brilho dentro da íris."""
from cabecas6 import *
q_=lambda t:t.split()
OF6={ # olho da direita de quem olha (canto de dentro à esquerda)
'normal':q_("..#####.. .#######. ##sdddd## #WIW##IW# .WId##IW. ..WIiIW.. ...####.."),
'bravo':q_("......### ...#####. ######s#. .#WIW#IW# ..Id##IW. ..WIiIW.. ...####.."),
'desconfiado':q_("......... ..PPPPPP. ######### #########  .WIW#IW#. ..IddIW.. ...###..."),
'triste':q_("##....... .#####... .########. ##sWIW#IW# .#WId##IW. ..WIiiW.. ...###..."),
'sono':q_("......... ......... .PPPPPPP. #PPPPPPP# ######### .WI##IW#. ..####..."),
'feliz':q_("......... ......... ..#####.. .#######. ##.....## #.......# ........."),
'fechado':q_("......... ......... ......... #.......# ##.....## .#######. ..#...#.."),
'surpreso':q_("..#####.. .#WWWWW#. #WWdddWW# #WdIW#dW# #WdI##dW# #WWdidWW# .#WWWWW#. ..#####.."),
'piscada':None}
OP6={ # perfil: nariz à direita
'normal':q_("..####. .###### #sdddd# .WIW##. .WId##. ..WIi.. ...##.."),
'bravo':q_("##..... #####.. ##s#### .WIW##. .WId##. ..WIi.. ...##.."),
'desconfiado':q_("....... .PPPPP. ####### ###### .WIW#.. ..Id#.. ...#..."),
'triste':q_("....### ..##### ####### #sIW#.. .WId##. ..WIi.. ...##.."),
'sono':q_("....... ....... .PPPP.. PPPPPP. ####### .WI##.. ..##..."),
'feliz':q_("....... ....... ..###.. .#####. ##...#. #...... ......."),
'fechado':q_("....... ....... ....... #...... ##...#. .#####. .#..#.."),
'surpreso':q_("..###.. .#WWW#. #WWddW# #WdW#d# #WdI#d# #WWddW# .#WWW#. ..###..")}
NO6={'normal':'Normais','bravo':'Bravos','desconfiado':'Desconfiados','triste':'Tristes','sono':'Sonolentos','feliz':'Felizes','surpreso':'Surpresos','piscada':'Piscadinha','fechado':'Fechados'}
KC6={'#':OUT,'W':(255,250,240),'s':(203,190,184),'d':RR['olho'][0],'I':RR['olho'][1],'i':RR['olho'][2],'P':RR['pelo'][1]}
def olhos6(tipo,v):
    img=np.zeros((H,W,4),np.uint8)
    if v=='c': return img
    def bota(l,x,y,esp=False):
        n=max(map(len,l))
        for j,s in enumerate(l):
            for i,z in enumerate(s):
                if z!='.': img[y+j,(x+n-1-i) if esp else x+i]=KC6[z]+(255,)
    if v=='f':
        d=OF6['normal' if tipo=='piscada' else tipo];e=OF6['feliz' if tipo=='piscada' else tipo];bota(d,61,48);bota(e,45,48,True)
    else: bota(OP6['feliz' if tipo=='piscada' else tipo],57+11,48)
    return img
