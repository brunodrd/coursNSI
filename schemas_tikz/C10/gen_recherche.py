# Génère les quatre schémas TikZ du module
T="\\input{pre.tex}\n\\begin{document}\\begin{tikzpicture}\n%s\n\\end{tikzpicture}\\end{document}\n"
L=[]
def w(n):
    open(n+'.tex','w').write(T%'\n'.join(L)); L.clear()
def cell(x,y,c,col='valcol',s=6.6,dr='trait,thick',tc='trait'):
    c={' ':r'\textvisiblespace','?':'?'}.get(c,c)
    L.append(r"\node[draw=%s,fill=%s,minimum size=%smm,inner sep=0,font=\ttfamily,text=%s] at (%.2f,%.2f){\strut %s};"%(dr,col,s,tc,x,y,c))
def mot(x0,y,m,W,cols={},**k):
    for i,c in enumerate(m): cell(x0+i*W,y,c,cols.get(i,'white'),**k)
def lab(x,y,t,a='west',st='note'): L.append(r"\node[%s,anchor=%s] at (%.2f,%.2f){%s};"%(st,a,x,y,t))
def cadre(x,y): L.append(r"\node[draw=accent,line width=1.6pt,minimum size=6.6mm] at (%.2f,%.2f){};"%(x,y))
W=.66
# 1
for x0,t,k,titre in ((0,'?????x??????',6,'lettre absente du motif'),(9.0,'?????a??',2,'lettre présente dans le motif')):
    lab(x0-.33,1.0,titre,st='titre')
    mot(x0,0,t,W,{5:'refcol'}|{i:'valcol' for i in range(12) if i!=5}); cadre(x0+5*W,0)
    mot(x0,-1.0,'banane',W)
    mot(x0+k*W,-2.0,'banane',W,{3:'vertclair'} if k==2 else {})
    L.append(r"\draw[pris](%.2f,-2.0)--node[below,font=\sffamily\small,text=accent]{décalage : %d}(%.2f,-2.0);"%(x0-.33,k,x0+k*W-.4) if k==6 else r"\draw[pris](%.2f,-2.0)--(%.2f,-2.0);\node[font=\sffamily\small,text=accent,anchor=west] at (%.2f,-2.75){décalage : 2};"%(x0-.33,x0+k*W-.4,x0-.33))
w('deux_decalages')
# 2
W=.68; tx='la cabane aux bananes'
for i,c in enumerate(tx):
    cell(i*W,0,c); L.append(r"\node[oct] at (%.2f,0.55){%d};"%(i*W,i))
for r,(p,d) in enumerate(((0,5),(5,2),(7,6),(13,1),(14,6))):
    y=-1.05-.95*r; ok=p==14
    mot(p*W,y,'banane',W,{i:'vertclair' for i in range(6)} if ok else {})
    q=p+5; L.append(r"\begin{scope}[on background layer]\draw[draw=accent!60,dashed](%.2f,-.33)--(%.2f,%.2f);\end{scope}"%(q*W,q*W,y+.33)); cadre(q*W,y)
    c=tx[q]; t='lettre lue : %s, décalage de %d'%(c,d) if not ok else 'motif trouvé'
    if p<10: lab((p+6)*W-.2,y,t,st='note,fill=white,inner sep=2pt')
    else: lab(p*W-.45,y,t,'east',st='note,fill=white,inner sep=2pt')
w('horspool_banane')
# 3
W=.66; tx='un marin mange un bonbon'; a=5; b=17
for i in range(a,b): cell((i-a)*W,0,tx[i],'refcol' if i==10 else 'vertclair' if i==11 else 'valcol'); L.append(r"\node[oct] at (%.2f,0.55){%d};"%((i-a)*W,i))
cadre((10-a)*W,0)
for p,y,c,t in ((6,-1.0,{5:'vertclair',4:'refcol'},'échec : « a » sous « o »'),(9,-2.0,{},'Horspool regarde « n » : 3 cases'),(11,-3.0,{},'première règle, « a » absent : 5 cases')):
    mot((p-a)*W,y,'bonbon',W,c); lab((b-a)*W+.05,y,t.replace('« a » sous « o »','« a » face à « o »'),st='note,text=trait')
w('regle_echec')
# 4
tx='jonbon???'
for i,c in enumerate(tx): cell(i*W,0,c,'refcol' if i==0 else 'vertclair' if i<6 else 'valcol')
cadre(0,0)
for p,y,c,t in ((0,-1.0,{0:'refcol'}|{i:'vertclair' for i in range(1,6)},'échec sur « j »'),(1,-2.0,{},'première règle : 1 case'),(3,-3.0,{0:'vertclair',1:'vertclair',2:'vertclair'},'seconde règle : 3 cases')):
    mot(p*W,y,'bonbon',W,c); lab(9*W+.1,y,t,st='note,text=trait')
w('regle_fin_reconnue')
# 5
W=.9; tx='bonbons'; m='bons'
lab(-.75,0,'texte','east',st='note,text=trait'); lab(-.75,.62,r'indices','east',st='oct')
for i,c in enumerate(tx): cell(i*W,0,c,s=9); L.append(r"\node[oct] at (%.2f,0.62){%d};"%(i*W,i))
for i in range(4):
    y=-1.55-1.45*i; cols={}; e=None
    for j in range(4):
        if tx[i+j]==m[j]: cols[j]='vertclair'
        else: cols[j]='refcol'; e=j; break
    mot(i*W,y,m,W,cols,s=9)
    for j in range(4): L.append(r"\node[oct,text=accent] at (%.2f,%.2f){%d};"%((i+j)*W,y+.6,j))
    lab(-.75,y,r'\ttfamily i = %d'%i,'east',st='note,text=trait')
    if e is not None: L.append(r"\node[draw=accent,line width=1.6pt,minimum size=9mm] at (%.2f,%.2f){};"%((i+e)*W,y))
    t=r'échec pour {\ttfamily j = %d} :\\texte, indice {\ttfamily i + j = %d}'%(e,i+e) if e is not None else r'motif trouvé\\à l’indice 3'
    lab(6.75,y,t,st='note,text=trait,align=left')
lab(-.75,-1.55+.6,r'\color{accent}indices {\ttfamily j}','east',st='oct')
w('recherche_naive')
