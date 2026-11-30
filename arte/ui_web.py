import json,base64,io
from PIL import Image
def ab(n):
    im=Image.open('ui/'+n+'.png');bb=im.getchannel('A').getbbox();return im.crop(bb)
def red(im,w=None,h=None):
    if w:h=round(im.height*w/im.width)
    else:w=round(im.width*h/im.height)
    return im.resize((w,h),Image.LANCZOS)
def b64(im,fmt='WEBP'):
    b=io.BytesIO()
    if fmt=='WEBP':im.save(b,'WEBP',quality=90,method=6)
    else:im.save(b,'PNG',optimize=True)
    return 'data:image/%s;base64,'%fmt.lower()+base64.b64encode(b.getvalue()).decode()
J={}
for i,k in enumerate(['jan_creme','jan_azul','jan_vinho']):J[k]=b64(red(ab('janelas_%d'%i),w=200))
for i,k in enumerate(['bt_creme','bt_creme2','bt_azul','bt_azul2','bt_ouro','bt_ouro2','bt_cinza','bt_cinza2']):J[k]=b64(red(ab('botoes_%d'%i),w=300))
for i,k in enumerate(['mp_mesa1','mp_duelo1','mp_mesa2','mp_duelo2','mp_mesa3','mp_chefe','mp_gato','mp_placa','mp_placa_ouro','mp_placa_x','mp_seta']):
    im=ab('mapa_%d'%i);J[k]=b64(red(im,h=96) if k!='mp_seta' else red(im,h=48))
for i,k in enumerate(['vt_meta','vt_pavio','vt_gorj','vt_benc','vt_item','vt_chance']):J[k]=b64(red(ab('vant_%d'%i),w=96))
J['ficha']=b64(red(ab('gato_velho_1'),w=64))
J['cadeado']=b64(red(ab('palco_0'),w=48))
J['palco']=b64(red(ab('palco_1'),w=420))
J['moldura']=b64(red(ab('palco_2'),w=128));J['moldura_sel']=b64(red(ab('palco_3'),w=128))
J['balcao']=b64(red(ab('balcao_0'),w=780))
json.dump(J,open('/home/claude/x1/ui_arte.json','w'))
print(sum(len(v) for v in J.values())//1024,'KB')
