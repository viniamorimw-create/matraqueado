# fábrica 3D -> pixel art: renderiza o Purim 3D em 8 direções (parado + 8 quadros de andar) em 3 passes: cor, luz e regiões
import bpy, math, numpy as np, mathutils, os, sys
OUT='/home/claude/poc3d/out'; os.makedirs(OUT,exist_ok=True)
RES=512   # 4x da saída (128 px), reduz depois
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath='/home/claude/matraqueado/kat4-3d/assets/purim_anim.glb')
for o in list(bpy.data.objects):
    if o.name=='Icosphere': bpy.data.objects.remove(o)
rig=bpy.data.objects['Purim_Rig']; me=bpy.data.objects['Purim']
giro=bpy.data.objects.new('giro',None); bpy.context.scene.collection.objects.link(giro); rig.parent=giro  # a ação anima o rig; quem gira é o pai
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
sc.render.resolution_x=sc.render.resolution_y=RES; sc.render.film_transparent=True; sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'
sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
# ---------- regiões por vértice: osso dominante + cor da textura ----------
grupos={g.index:g.name for g in me.vertex_groups}
def parte(nome):
    if nome.startswith('cauda'): return 'cauda'
    if nome in ('cabeca','pescoco') or nome.startswith('orelha'): return 'cabeca'
    if nome.startswith('mao'): return 'mao'
    if nome.startswith('pe.'): return 'pe'
    if nome.startswith('coxa') or nome.startswith('canela') or nome=='quadril': return 'perna'
    return 'tronco'
dono=[]
for v in me.data.vertices:
    best=max(v.groups,key=lambda g:g.weight) if len(v.groups) else None
    dono.append(parte(grupos[best.group]) if best else 'tronco')
img=bpy.data.images['purim_cor']; W,H=img.size; tex=np.array(img.pixels[:]).reshape(H,W,4)
uv=me.data.uv_layers.active.data
REGCOR={1:(0.9,0.1,0.1),2:(0.1,0.9,0.1),3:(0.1,0.1,0.9),4:(0.9,0.9,0.1),5:(0.9,0.1,0.9),6:(0.1,0.9,0.9),7:(0.5,0.0,0.0),8:(0.0,0.5,0.0),9:(0.0,0.0,0.5),10:(0.5,0.5,0.0),11:(0.5,0.0,0.5)}
def classe(r,g,b):
    mx,mn=max(r,g,b),min(r,g,b)
    if r>0.55 and g<0.3 and b<0.3: return 'vermelho'
    if b>r+0.08 and b>0.35: return 'azul'
    if r>0.7 and g>0.5 and b<0.35 and r-b>0.4: return 'ouro'
    if r>0.6 and g>0.35 and b>0.35 and r-g<0.35 and r-g>0.12 and (r+g+b)/3<0.68: return 'rosa'
    if (r+g+b)/3>0.62: return 'creme'
    return 'marrom'
def regiao(p,c,mat):
    if mat==1: return 3
    if c=='vermelho': return 7
    if c=='azul': return 3
    if c=='ouro': return 8
    if c=='rosa': return 4
    if c=='creme': return {'cabeca':2,'cauda':2,'mao':2,'tronco':6,'perna':9,'pe':11}[p]
    return {'cabeca':1,'cauda':1,'mao':5,'tronco':5,'perna':9,'pe':10}[p]
cor_reg=me.data.color_attributes.new('regiao','FLOAT_COLOR','CORNER')
for poly in me.data.polygons:
    for li in poly.loop_indices:
        vi=me.data.loops[li].vertex_index; u,v=uv[li].uv; px=tex[min(H-1,max(0,int(v*H))),min(W-1,max(0,int(u*W)))]
        rid=regiao(dono[vi],classe(*px[:3]),poly.material_index); c=REGCOR[rid]; cor_reg.data[li].color=(c[0],c[1],c[2],1)
# ---------- materiais dos passes ----------
def mat_emissao(nome, tipo):
    m=bpy.data.materials.new(nome); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); e=nt.nodes.new('ShaderNodeEmission')
    if tipo=='cor':
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=img; t.interpolation='Linear'; nt.links.new(t.outputs[0],e.inputs[0])
    elif tipo=='regiao':
        a=nt.nodes.new('ShaderNodeVertexColor'); a.layer_name='regiao'; nt.links.new(a.outputs[0],e.inputs[0])
    nt.links.new(e.outputs[0],o.inputs[0]); return m
def mat_luz():
    m=bpy.data.materials.new('luz'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); d=nt.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(0.8,0.8,0.8,1); nt.links.new(d.outputs[0],o.inputs[0]); return m
def mat_padrao(nome, tipo):
    # máscara de padrão de pelagem presa no corpo (coordenada do objeto): fica igual em todos os quadros e direções
    m=bpy.data.materials.new(nome); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); e=nt.nodes.new('ShaderNodeEmission')
    tc=nt.nodes.new('ShaderNodeTexCoord'); r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'
    if tipo=='listras':
        w=nt.nodes.new('ShaderNodeTexWave'); w.wave_type='BANDS'; w.bands_direction='Z'; w.inputs['Scale'].default_value=4.2; w.inputs['Distortion'].default_value=2.5; w.inputs['Detail'].default_value=1.0
        nt.links.new(tc.outputs['Object'],w.inputs['Vector']); nt.links.new(w.outputs['Fac'],r.inputs[0]); r.color_ramp.elements[0].position=0.0; r.color_ramp.elements[1].position=0.62
    else:
        v=nt.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=5.5; v.feature='F1'
        nt.links.new(tc.outputs['Object'],v.inputs['Vector']); nt.links.new(v.outputs['Distance'],r.inputs[0]); r.color_ramp.elements[0].color=(1,1,1,1); r.color_ramp.elements[1].color=(0,0,0,1); r.color_ramp.elements[1].position=0.33
    nt.links.new(r.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],o.inputs[0]); return m
MAT={'cor':mat_emissao('p_cor','cor'),'regiao':mat_emissao('p_reg','regiao'),'luz':mat_luz(),'listras':mat_padrao('p_listras','listras'),'manchas':mat_padrao('p_manchas','manchas')}
olhos_cor=mat_emissao('p_cor_olhos','cor')  # o material dos olhos usa a mesma textura
def usar(passe):
    for i in range(len(me.data.materials)): me.data.materials[i]=MAT[passe]
# ---------- câmera e luz ----------
ELEV=math.radians(35); D=10; CZ=0.78
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera=cam
cam.data.type='ORTHO'; cam.data.ortho_scale=1.74
cam.location=(0, D*math.cos(ELEV), CZ+D*math.sin(ELEV)); cam.rotation_euler=(math.radians(90)-ELEV,0,math.radians(180))
sol=bpy.data.objects.new('sol',bpy.data.lights.new('sol','SUN')); sc.collection.objects.link(sol); sol.data.energy=3.2
# luz vem de cima, à esquerda da tela e um pouco da frente (tela-esquerda = mundo +X)
sol.rotation_euler=mathutils.Vector((-0.55, 0.45, 0.70)).to_track_quat('Z','Y').to_euler()
sol.rotation_euler=(mathutils.Vector((0.55,0.45,0.70))).to_track_quat('Z','Y').to_euler()
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[1].default_value=0.35
DIRS={'frente':0,'diag_fd':45,'direita':90,'diag_cd':135,'costas':180,'diag_ce':-135,'esquerda':-90,'diag_fe':-45}
acoes={a.name:a for a in bpy.data.actions}
def pose(acao, quadro):
    rig.animation_data_create(); rig.animation_data.action=acoes[acao]; sc.frame_set(int(quadro))
def passe_cfg(passe):
    usar(passe)
    if passe=='luz': sc.cycles.samples=24; sc.cycles.filter_width=1.5; sol.hide_render=False
    else: sc.cycles.samples=4 if passe=='cor' else 1; sc.cycles.filter_width=1.5 if passe=='cor' else 0.01; sol.hide_render=True
    wd.node_tree.nodes['Background'].inputs[1].default_value=0.35 if passe=='luz' else 0.0
LISTA=[('parado',0,0)]+[('andando',i,int(i*24/8)) for i in range(8)]
so=sys.argv[-1] if sys.argv[-1] in DIRS else None
PASSES=sys.argv[-2].split(',') if len(sys.argv)>2 and ',' in sys.argv[-2] else ['cor','luz','regiao','listras','manchas']
for passe in PASSES:
    passe_cfg(passe)
    for d,ang in DIRS.items():
        if so and d!=so: continue
        giro.rotation_euler=(0,0,math.radians(ang))
        for anim,i,q in LISTA:
            pose(anim,q); sc.render.filepath=f'{OUT}/{d}_{anim}_{i}_{passe}.png'; bpy.ops.render.render(write_still=True)
print('ok')
