# Génère les six schémas TikZ du module
T=r"""\input{pre.tex}
\begin{document}\begin{tikzpicture}
%s
\end{tikzpicture}\end{document}
"""
def w(n,l): open(n+'.tex','w').write(T%'\n'.join(l))
B=r"draw=trait,thick,rounded corners=2pt,minimum width=%smm,minimum height=6.5mm,inner sep=1pt,font=\ttfamily\small"
# 1. arbre naïf
nodes=[];x=[0]
def arb(n,d):
    if n<=1: px=x[0]*1.72; x[0]+=1; i=len(nodes); nodes.append((n,px,d,[])); return i
    a=arb(n-1,d+1); b=arb(n-2,d+1); i=len(nodes); nodes.append((n,(nodes[a][1]+nodes[b][1])/2,d,[a,b])); return i
arb(5,0); L=[];tr=[]
for i,(n,px,d,f) in enumerate(nodes):
    col='refcol' if n<=1 else 'valcol'
    L.append(r"\node[%s,fill=%s] (n%d) at (%.2f,%.2f){fib(%d)};"%(B%13,col,i,px,-1.25*d,n))
    for j in f: tr.append(r"\draw[fl](n%d.south)--(n%d.north);"%(i,j))
def desc(i): 
    r=[i]
    for j in nodes[i][3]: r+=desc(j)
    return r
bx=[]
for i,(n,px,d,f) in enumerate(nodes):
    if n==3:
        D=desc(i); bx.append(r"\begin{scope}[on background layer]\node[draw=accent,dashed,thick,rounded corners=4pt,inner sep=5pt,fit=%s]{};\end{scope}"%''.join('(n%d)'%j for j in D))
L=[r"\usetikzlibrary{fit}"]+L+tr+bx
L.append(r"\node[note,text=accent,anchor=west] at (9.0,0.0){le même calcul,\\fait deux fois};")
w('fib_appels',L)
# 2. mémoïsation
L=[];y=0
pos={5:(0,0),4:(-1.3,-1.25),3:(-2.6,-2.5),2:(-3.9,-3.75),1:(-5.2,-5)}
for n,(a,b) in pos.items(): L.append(r"\node[%s,fill=%s] (g%d) at (%.2f,%.2f){fib(%d)};"%(B%14,'refcol' if n==1 else 'valcol',n,a,b,n))
for n in (5,4,3,2):
    a,b=pos[n]; L.append(r"\draw[fl](g%d.south)--(g%d.north);"%(n,n-1))
    m=n-2; L.append(r"\node[%s,fill=%s] (d%d) at (%.2f,%.2f){fib(%d)};"%(B%14,'refcol' if m<=1 else 'vertclair',n,a+1.3,b-1.25,m))
    L.append(r"\draw[fl](g%d.south)--(d%d.north);"%(n,n))
for y,col,t in ((0,'valcol','calculé, puis rangé dans memo'),(-0.8,'vertclair','relu dans memo'),(-1.6,'refcol','cas de base')):
    L.append(r"\node[draw=trait,thick,fill=%s,minimum size=4.5mm] at (3.6,%.2f){};\node[note,anchor=west,text=trait] at (4.0,%.2f){%s};"%(col,y,y,t))
w('fib_memo',L)
# 3. monnaie, arbre
L=[r"\node[%s,fill=valcol] (r) at (0,0){13};"%(B%9)]
c={4:'vertclair',7:'refcol',8:'accent!22'}
for s,px in ((8,-4.8),(9,0),(12,4.8)):
    p=13-s; L.append(r"\node[%s,fill=%s] (a%d) at (%.2f,-1.7){%d};\draw[fl](r)--node[etiq]{pièce de %d}(a%d);"%(B%9,c.get(s,'valcol'),s,px,s,p,s))
    for k,p in enumerate((5,4,1)):
        q=s-p; L.append(r"\node[%s,fill=%s] (b%d%d) at (%.2f,-3.4){%d};\draw[fl](a%d)--node[etiq]{%d}(b%d%d);"%(B%9,c.get(q,'valcol'),s,k,px+(k-1)*1.55,q,s,p,s,k))
        L.append(r"\node[text=gray] at (%.2f,-3.95){\dots};"%(px+(k-1)*1.55))
w('monnaie_appels',L)
# 4. tableau
nb=[0,1,2,3,1,1,2,3]; L=[]; W=1.05
for i in range(14):
    v=str(nb[i]) if i<8 else ('?' if i==8 else '')
    col='refcol' if i==8 else ('vertclair' if i in (3,4,7) else 'valcol') if i<8 else 'white'
    L.append(r"\node[draw=trait,thick,fill=%s,minimum width=10.5mm,minimum height=9mm,font=\sffamily] (c%d) at (%.2f,0){%s};\node[oct] at (%.2f,-0.68){%d};"%(col,i,i*W,v,i*W,i))
L.append(r"\node[draw=accent,line width=1.6pt,minimum width=10.5mm,minimum height=9mm] at (%.2f,0){};"%(8*W))
for i,p,h in ((3,5,2.5),(4,4,1.75),(7,1,1.0)):
    L.append(r"\draw[arc,rounded corners=4pt](c%d.north)--(%.2f,%.2f)--node[etiq,pos=.5,font=\sffamily\small]{pièce de %d}(%.2f,%.2f)--(%.2f,0.47);"%(i,i*W,h,p,8*W+{5:.3,4:0,1:-.3}[p],h,8*W+{5:.3,4:0,1:-.3}[p]) if p!=1 else r"\draw[arc,rounded corners=4pt](c7.north)--(%.2f,1.0)--(%.2f,1.0)--(%.2f,0.47);\node[etiq,font=\sffamily\small,anchor=east] at (%.2f,0.95){pièce de 1};"%(7*W,8*W-.3,8*W-.3,7*W-.1))
L.append(r"\node[note,anchor=west] at (%.2f,1.3){cases pas encore\\remplies};"%(9.6*W))
w('monnaie_tableau',L)
# 5. pyramide
P=[[5],[8,2],[7,4,9],[1,6,3,5],[3,4,7,8,2],[8,5,2,1,9,4]]; che=[0,1,2,3,3,4]; L=[]
assert sum(P[i][che[i]] for i in range(6))==38
for i in range(6):
    for j in range(i+1):
        L.append(r"\node[draw=trait,thick,fill=%s,minimum size=9mm,font=\sffamily] (p%d%d) at (%.2f,%.2f){%d};"%('refcol' if che[i]==j else 'valcol',i,j,(j-i/2)*1.4,-1.15*i,P[i][j]))
    L.append(r"\node[note,anchor=east] at (-4.4,%.2f){ligne %d};"%(-1.15*i,i))
for i in range(5):
    for j in range(i+1):
        for k in (j,j+1):
            s='pris,-' if che[i]==j and che[i+1]==k else 'lien,draw=gray!50'
            L.append(r"\draw[%s](p%d%d)--(p%d%d);"%(s,i,j,i+1,k))
w('pyramide',L)
