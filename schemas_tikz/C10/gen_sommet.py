# Génère sommet_appels.tex : profil d'altitude et trois étapes de la recherche
t=[1200,1500,1900,1650,1300,1380,1600,1750,1680,1550]; W=1.2; L=[]
Y=lambda a:(a-1200)/700*1.9
for a,b in ((5,9),): L.append(r"\fill[vertclair] (%.2f,-0.15) rectangle (%.2f,2.45);"%(a*W-.6,b*W+.6))
L.append(r"\draw[trait,very thick] "+'--'.join("(%.2f,%.2f)"%(i*W,Y(a)) for i,a in enumerate(t))+";")
for i,a in enumerate(t): L.append(r"\fill[%s] (%.2f,%.2f) circle (%s);"%('accent' if i in (2,7) else 'trait',i*W,Y(a),'2.6pt' if i in (2,7) else '1.8pt'))
L.append(r"\node[note,text=accent,anchor=south] at (%.2f,%.2f){sommet};\node[note,text=accent,anchor=south] at (%.2f,%.2f){sommet};"%(2*W,Y(1900)+.05,7*W,Y(1750)+.05))
for i in range(10): L.append(r"\node[oct] at (%.2f,-0.45){%d};"%(i*W,i))
g,d=0,9; y=-1.05
while True:
    m=(g+d)//2
    for i,a in sorted(enumerate(t),key=lambda x:g<=x[0]<=d):
        on=g<=i<=d
        L.append(r"\node[draw=%s,thick,fill=%s,text=%s,minimum width=12mm,minimum height=8mm,inner sep=0,font=\sffamily\small] at (%.2f,%.2f){%d};"%('trait' if on else 'gray!40','valcol' if on and g<d else 'vertclair' if on else 'white','trait' if on else 'gray!50',i*W,y,a))
    if g==d: L.append(r"\node[note,anchor=west,text=trait] at (%.2f,%.2f){une seule case :\\c'est un sommet};"%(9*W+.75,y)); break
    for i in (m,m+1): L.append(r"\node[draw=accent,line width=1.6pt,minimum width=12mm,minimum height=8mm] at (%.2f,%.2f){};"%(i*W,y))
    if t[m]<t[m+1]: s=r"%d < %d : à droite"; ng,nd=m+1,d
    else: s=r"%d > %d : à gauche"; ng,nd=g,m
    s=s.replace('<','$<$').replace('>','$>$')%(t[m],t[m+1])
    L.append(r"\node[note,anchor=west,text=trait] at (%.2f,%.2f){%s};"%(9*W+.75,y,s))
    g,d=ng,nd; y-=1.25
open('sommet_appels.tex','w').write("\\input{pre.tex}\n\\begin{document}\\begin{tikzpicture}\n%s\n\\end{tikzpicture}\\end{document}\n"%'\n'.join(L))
