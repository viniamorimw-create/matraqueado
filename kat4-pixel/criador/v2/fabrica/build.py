from seg import *
import json,os
OUT='/home/claude/matraqueado/kat4-pixel/criador/pecas/';os.makedirs(OUT,exist_ok=True)
NM={HEAD:'cabeca',TORSO:'tronco',LEGS:'pernas',TAIL:'cauda'}
def near_fill(piece,allow,dist,bad=None):
    "pinta os pixels de allow a até dist px da peça com a cor clara mais próxima"
    op=piece[...,3]>0;good=op&(lum(piece[...,:3].astype(float))>34)
    if bad is not None: good&=~bad
    if not good.any(): return piece
    d=ndi.distance_transform_edt(~op);_,(iy,ix)=ndi.distance_transform_edt(~good,return_indices=True)
    m=allow&~op&(d<=dist);o=piece.copy();o[m]=piece[iy[m],ix[m]];return o
def shift(a,dx,dy):
    o=np.zeros_like(a);h,w=a.shape[:2]
    ys,xs=max(0,dy),max(0,dx);ye,xe=min(h,h+dy),min(w,w+dx)
    o[ys:ye,xs:xe]=a[ys-dy:ye-dy,xs-dx:xe-dx];return o
def over(b,t):
    o=b.copy();m=t[...,3]>0;o[m]=t[m];return o
def hc(h):
    xs=np.where((h[...,3]>0)[20:60].any(0))[0];return (xs.min()+xs.max())/2
def run(ch):
    a,M=segall(ch);P={p:{} for p in NM};WY={};anc={};scarf={};hat={}
    for r,c in cells():
        sl=(slice(r*H,r*H+H),slice(c*W,c*W+W));cell=a[sl];m=M[sl];op=cell[...,3]>0;v=view(r,c)
        pc={p:np.where((m==p)[...,None],cell,0) for p in NM}
        xs=np.where((m==HEAD)[:60].any(0))[0];cx=int(xs.min()+xs.max())//2
        lg=m==LEGS;cols=range(cx+2,cx+12) if v=='c' else range(cx-8,cx+9)
        t=[np.where(lg[:,q])[0].min() for q in cols if lg[:,q].any()];wy=int(np.median(t))
        yy,xx=np.mgrid[:H,:W]
        def acima(p,n): # colunas onde a peça existe logo abaixo (até n px)
            q=m==p;o=np.zeros_like(q)
            for k in range(1,n+1): o[:-k]|=q[k:]
            return o
        def entre(q): return (np.cumsum(q,1)>0)&(np.cumsum(q[:,::-1],1)[:,::-1]>0)
        L=pc[LEGS]
        if v=='c':
            mir=np.zeros_like(L)
            for x in range(W):
                if 0<=2*cx-x<W: mir[:,x]=L[:,2*cx-x]
            hid=(m==TAIL)&(L[...,3]==0);L=np.where((hid&(mir[...,3]>0))[...,None],mir,L)
        if (ch,r,c) in (('purim',5,1),('guaxinim',4,1),('guaxinim',5,1)): # costas: a cauda tapa a perna esquerda, então ela é a direita espelhada
            b_=np.where((m==LEGS)[130:].any(0))[0];ex=b_.min()+b_.max();L=pc[LEGS].copy();L[:,:ex//2+1]=0
            for x in range(ex//2+1):
                if 0<=ex-x<W: L[:,x]=pc[LEGS][:,ex-x]
        ql=L[...,3]>0
        L=near_fill(L,(m!=LEGS)&op&(entre(ql)|entre(ql.T).T)&(yy>=wy-1)&((v!='c')|(yy<wy+(26 if ch=='agata' else 12)))&((v not in 'de')|(r==5)|((xx-cx)*(1 if v=='d' else -1)>-15))&(m!=HEAD),14)
        L=near_fill(L,(m==TORSO)&acima(LEGS,7)&(yy<wy+6)&(np.abs(xx-cx)<19),7)
        if v in 'de' and r!=5:
            sd=(xx-cx)*(1 if v=='d' else -1)
            L=near_fill(L,(m==TORSO)&acima(LEGS,30)&(yy>=wy)&(sd>-14)&(sd<9),30)
        pc[LEGS]=L
        T=pc[TORSO];qt=T[...,3]>0
        T=near_fill(T,(m==HEAD)&acima(TORSO,6)&(np.abs(xx-cx)<15),6)
        if v=='c':
            T=near_fill(T,(m==TAIL)&entre(qt)&(yy<=wy+1),30)
        pc[TORSO]=T
        if v!='c':
            A=pc[TAIL];qa=A[...,3]>0;o=np.zeros_like(qa);q_=qa[:,::-1] if v=='e' else qa
            dr=np.array([np.where(l)[0].max() if l.any() else -99 for l in q_]);raiz=(dr>=dr.max()-5)[:,None]
            for k in range(1,11):
                if v=='e': o[:,:-k]|=qa[:,k:]
                else: o[:,k:]|=qa[:,:-k]
            pc[TAIL]=near_fill(A,((m==TORSO)|(m==LEGS))&o&raiz,10)
        # traço novo na borda que ficava escondida
        for p in NM:
            q=pc[p][...,3]>0;cl=q&(lum(pc[p][...,:3].astype(float))>=32)
            od=ORD['c' if v=='c' else 'f'];cima=np.isin(m,od[od.index(p)+1:])
            e=ndi.binary_dilation(cl)&~q&op&cima
            pc[p]=np.where(e[...,None],np.array([18,7,9,255],np.uint8),pc[p])
        for p in (LEGS,TAIL): # tira fiapos de contorno soltos
            q=pc[p][...,3]>0;cl=q&(lum(pc[p][...,:3].astype(float))>=32)
            fora=q&~ndi.binary_dilation(cl,np.ones((5,5)))&(yy<126)
            l_,n_=ndi.label(q&~fora,np.ones((3,3)))
            for i_ in range(1,n_+1):
                if (cl&(l_==i_)).sum()<12: fora|=l_==i_
            pc[p]=np.where((fora&(m!=p))[...,None],0,pc[p]).astype(np.uint8)
        WY[r,c]=wy
        for p in NM:P[p][r,c]=pc[p]
    if ch in('purim','guaxinim','jason'):   # 2ª metade do passo de frente: corpo espelhado da 1ª, cauda sempre do mesmo lado
        for c in range(4,8):
            s=c-4;h0=hc(P[HEAD][0,s]);h1=hc(P[HEAD][0,c])
            for p in (TORSO,LEGS): P[p][0,c]=shift(P[p][0,s][:,::-1],int(round(h1-(W-1-h0))),0)
            P[TAIL][0,c]=shift(P[TAIL][0,s],int(round(h1-h0)),0)
    if ch=='agata': P[TORSO][1,1]=shift(P[TORSO][1,0],int(round(hc(P[HEAD][1,1])-hc(P[HEAD][1,0]))),0);P[TAIL][1,1]=shift(P[TAIL][1,0],int(round(hc(P[HEAD][1,1])-hc(P[HEAD][1,0]))),0)
    for r,c in cells():
        h=P[HEAD][r,c];x=int(round(hc(h)));hb=np.where((h[...,3]>0)[:,x-8:x+9].any(1))[0].max()
        anc[r,c]=[x,int(hb),x,WY[r,c]]
    for r in range(4):
        d=int(np.median([anc[r,c][3]-anc[r,c][1] for c in range(8)]))
        for c in range(8): anc[r,c][3]=anc[r,c][1]+d
    extra={}
    if ch=='purim':
        sc={}
        for r,c in cells():
            t=P[TORSO][r,c];R,G,B=[t[...,i].astype(int) for i in range(3)];yy=np.arange(H)[:,None]
            red=(R>G*2.3)&(R>85)&(t[...,3]>0)&(G<100)&(yy<92)
            if red.sum()<8: sc[r,c]=np.zeros_like(t);continue
            red=ndi.binary_closing(red,np.ones((3,3)))&(t[...,3]>0)
            s=red|(ndi.binary_dilation(red,np.ones((3,3)))&(lum(t[...,:3].astype(float))<32)&(t[...,3]>0))
            sc[r,c]=np.where(s[...,None],t,0);P[TORSO][r,c]=near_fill(np.where(s[...,None],0,t).astype(np.uint8),s,40,lum(t[...,:3].astype(float))<150)
        extra['lenco']=sc
    if ch=='agata':
        ht={}
        for r,c in cells():
            h=P[HEAD][r,c];R,G,B=[h[...,i].astype(int) for i in range(3)];op=h[...,3]>0
            top=np.where(op.any(1))[0].min();yy=np.arange(H)[:,None]
            S=op&(R>150)&(G>R*.66)&(B<G*.72)&(yy<top+34)
            l,n=ndi.label(S,np.ones((3,3)));sz=ndi.sum(S,l,range(1,n+1));S=np.isin(l,[i+1 for i in range(n) if sz[i]>=25])
            # aba: pixels de palha mais baixos de cada coluna, reta ajustada pelas pontas
            ys_,xs_=np.where(S);x0,x1=xs_.min(),xs_.max()
            pa=[(x,np.where(S[:,x])[0].max()) for x in list(range(x0+2,x0+13))+list(range(x1-12,x1-1)) if S[:,x].any()]
            pa=[(x,y) for x,y in pa if y<top+30];k1,k0=np.polyfit(*zip(*pa),1)
            lim=k1*np.arange(W)+k0+3.5;bar=np.arange(W);xm=(x0+x1)/2;lim=lim+2.5*np.clip(1-((bar-xm)/((x1-x0)/2))**2,0,1)
            ab=op&(yy<=lim);S&=yy<=lim
            reg=ndi.binary_closing(np.pad(S,20),np.ones((19,19)))[20:-20,20:-20]&ab
            reg=ndi.binary_fill_holes(reg|S)
            sat=h[...,:3].max(-1).astype(int)-h[...,:3].min(-1);Lh=lum(h[...,:3].astype(float))
            banda=(sat<45)&(Lh<75)
            ear=reg&~S&~banda
            o=np.where(reg[...,None],h,0).astype(np.uint8)
            _,(iy,ix)=ndi.distance_transform_edt(~S,return_indices=True);o[ear]=h[iy[ear],ix[ear]]
            # contorno em volta
            out=ndi.binary_dilation(reg,ndi.generate_binary_structure(2,1))&~reg;o[out]=[18,7,9,255]
            ht[r,c]=o
        extra['chapeu']=ht
    allp={NM[p]:P[p] for p in NM};allp.update(extra)
    for n,d in allp.items():
        s=np.zeros((H*6,W*8,4),np.uint8)
        for (r,c),q in d.items(): s[r*H:r*H+H,c*W:c*W+W]=q
        im=Image.fromarray(s);im=im.quantize(255) if False else im
        im.save(f'{OUT}{ch}_{n}.png',optimize=True)
    return allp,{f'{r},{c}':v for (r,c),v in anc.items()},a
if __name__=='__main__':
    A={};D={}
    for ch in CH:
        D[ch],A[ch],a=run(ch)
        # confere: remontar dá o original?
        dif=0
        for r,c in cells():
            o=np.zeros((H,W,4),np.uint8);v=view(r,c)
            for n in (['pernas','tronco','lenco','cabeca','cauda'] if v=='c' else ['cauda','pernas','tronco','lenco','cabeca']):
                if n in D[ch]:o=over(o,D[ch][n][r,c])
            e=(o!=a[r*H:r*H+H,c*W:c*W+W]).any(-1).sum()
            if e: dif+=e;print(ch,r,c,e,end=' | ')
        print(ch,'pixels diferentes do original:',dif)
    json.dump(A,open(OUT+'../ancoras.json','w'),separators=(',',':'))
    def comp(hd,tr,lg,tl,ac,r,c):
        k=f'{r},{c}';v=view(r,c);o=np.zeros((H,W,4),np.uint8);al=A[lg][k];at=A[tr][k]
        to=(al[2]-at[2],al[3]-at[3]);ah=A[hd][k];ho=(to[0]+at[0]-ah[0],to[1]+at[1]-ah[1])
        aq=A[tl][k];tlo=(al[2]-aq[2],al[3]-aq[3])
        L=[(lg,'pernas',(0,0)),(tr,'tronco',to)]
        if 'l' in ac: z=A['purim'][k];L.append(('purim','lenco',(to[0]+at[0]-z[0],to[1]+at[1]-z[1])))
        L.append((hd,'cabeca',ho))
        if 'h' in ac: z=A['agata'][k];L.append(('agata','chapeu',(ho[0]+ah[0]-z[0],ho[1]+ah[1]-z[1]-2)))
        L=L+[(tl,'cauda',tlo)] if v=='c' else [(tl,'cauda',tlo)]+L
        for a_,n,(x,y) in L:o=over(o,shift(D[a_][n][r,c],x,y))
        return o
    mix=[('purim','guaxinim','jason','agata','h'),('guaxinim','purim','agata','purim',''),('jason','agata','purim','guaxinim','h'),('agata','jason','guaxinim','jason','l'),('purim','jason','jason','purim','')]
    cs=[(4,0),(4,1),(4,2),(4,3),(0,1),(0,5),(1,2),(1,6),(2,0),(2,5),(5,0),(5,1),(5,2)]
    o=np.zeros((H*len(mix),W*len(cs),4),np.uint8);o[...]=[90,110,120,255]
    for i,m in enumerate(mix):
        for j,(r,c) in enumerate(cs):
            s=(slice(i*H,i*H+H),slice(j*W,j*W+W));o[s]=over(o[s],comp(*m,r,c))
    Image.fromarray(o).resize((o.shape[1]*2,o.shape[0]*2),0).crop((0,0,W*7*2,H*len(mix)*2)).save('mixa.png')
    Image.fromarray(o).resize((o.shape[1]*2,o.shape[0]*2),0).crop((W*7*2,0,W*13*2,H*len(mix)*2)).save('mixb.png')
