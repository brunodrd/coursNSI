# Génère les chronogrammes du bit alterné
XA, XB = 2.4, 8.6
def doc(body):
    return "\\documentclass[tikz, border=6pt]{standalone}\n\\input{pre.tex}\n\\begin{document}\n\\begin{tikzpicture}[font=\\sffamily]\n"+body+"\n\\end{tikzpicture}\n\\end{document}\n"
def chrono(nom, H, items, titres=("Alice","Bob")):
    L=[]
    L.append(f"\\node[font=\\sffamily\\bfseries] at ({XA},0.5) {{{titres[0]}}};")
    L.append(f"\\node[font=\\sffamily\\bfseries] at ({XB},0.5) {{{titres[1]}}};")
    for x in (XA,XB):
        L.append(f"\\draw[trait, thick, -{{Stealth[length=3mm]}}] ({x},0.15) -- ({x},{-H});")
    L.append(f"\\node[note, anchor=north west] at ({XB+0.1},{-H+0.15}) {{temps}};")
    for it in items:
        k=it[0]
        if k=="msg" or k=="ack":
            _,y1,y2,lab,etat=it[:5]
            x1,x2=(XA,XB) if k=="msg" else (XB,XA)
            col="trait" if k=="msg" else "vert"
            if etat=="perdu":
                xm=x1+(x2-x1)*0.55; ym=y1+(y2-y1)*0.55
                L.append(f"\\draw[{col}, thick] ({x1},{y1}) -- ({xm:.2f},{ym:.2f});")
                L.append(f"\\node[accent, font=\\sffamily\\bfseries\\Large] at ({xm:.2f},{ym:.2f}) {{$\\times$}};")
                L.append(f"\\node[accent, font=\\sffamily\\scriptsize, anchor=south] at ({xm:.2f},{ym+0.12:.2f}) {{perdu}};")
                lx=x1+(x2-x1)*0.3; ly=y1+(y2-y1)*0.3
            else:
                L.append(f"\\draw[{col}, thick, -{{Stealth[length=2.5mm]}}] ({x1},{y1}) -- ({x2},{y2});")
                lx=(x1+x2)/2; ly=(y1+y2)/2
                if len(it)>5: lx=x1+(x2-x1)*it[5]; ly=y1+(y2-y1)*it[5]
            L.append(f"\\node[font=\\sffamily\\small, text={col}, fill=white, inner sep=1pt] at ({lx:.2f},{ly:.2f}) {{{lab}}};")
        elif k=="A":   # note côté Alice
            _,y,t=it[:3]; c=it[3] if len(it)>3 else "trait"
            L.append(f"\\node[font=\\sffamily\\small, text={c}, anchor=east, align=right] at ({XA-0.15},{y}) {{{t}}};")
        elif k=="B":
            _,y,t=it[:3]; c=it[3] if len(it)>3 else "trait"
            L.append(f"\\node[font=\\sffamily\\small, text={c}, anchor=west, align=left] at ({XB+0.15},{y}) {{{t}}};")
        elif k=="delai":
            _,y1,y2=it
            L.append(f"\\draw[decorate, decoration={{brace, amplitude=4pt}}, accent] ({XA-0.12},{y2}) -- ({XA-0.12},{y1});")
    open(nom+".tex","w").write(doc("\n".join(L)))

G="vert"; R="accent"
# 1. situation idéale (avec drapeaux)
chrono("bit_alterne_ideal",5.6,[
 ("A",-0.4,"M0, drapeau 0"),("msg",-0.4,-1.1,"M0 · 0","ok"),("B",-1.1,"M0 gardé",G),
 ("ack",-1.2,-1.9,"ACK 0","ok"),
 ("A",-2.1,"M1, drapeau 1"),("msg",-2.1,-2.8,"M1 · 1","ok"),("B",-2.8,"M1 gardé",G),
 ("ack",-2.9,-3.6,"ACK 1","ok"),
 ("A",-3.8,"M2, drapeau 0"),("msg",-3.8,-4.5,"M2 · 0","ok"),("B",-4.5,"M2 gardé",G),
 ("ack",-4.6,-5.3,"ACK 0","ok"),
])
# 2. solution naïve : ACK perdu => doublon
chrono("accuse_naif_doublon",6.0,[
 ("A",-0.4,"M0"),("msg",-0.4,-1.1,"M0","ok"),("B",-1.1,"M0 gardé",G),
 ("ack",-1.2,-1.9,"ACK","ok"),
 ("A",-2.1,"M1"),("msg",-2.1,-2.8,"M1","ok"),("B",-2.8,"M1 gardé",G),
 ("ack",-2.9,-3.6,"ACK","perdu"),
 ("delai",-2.1,-4.2),("A",-3.5,"délai dépassé",R),
 ("A",-4.2,"M1 renvoyé"),("msg",-4.2,-4.9,"M1","ok"),("B",-4.9,"M1 gardé\\\\une 2\\textsuperscript{e} fois !",R),
 ("ack",-5.1,-5.8,"ACK","ok"),
])
# 3. message perdu
chrono("bit_alterne_message_perdu",6.2,[
 ("B",-0.3,"attend le drapeau 0"),
 ("A",-0.4,"M0, drapeau 0"),("msg",-0.4,-1.1,"M0 · 0","ok"),("B",-1.1,"M0 gardé ;\\\\attend maintenant le drapeau 1",G),
 ("ack",-1.2,-1.9,"ACK 0","ok"),
 ("A",-2.1,"M1, drapeau 1"),("msg",-2.1,-2.8,"M1 · 1","perdu"),
 ("delai",-2.1,-3.9),("A",-3.2,"délai dépassé",R),
 ("A",-3.9,"M1 renvoyé, drapeau 1"),("msg",-3.9,-4.6,"M1 · 1","ok"),("B",-4.6,"M1 gardé ;\\\\attend maintenant le drapeau 0",G),
 ("ack",-4.7,-5.4,"ACK 1","ok"),
 ("A",-5.7,"M2, drapeau 0"),
])
# 4. ACK perdu
chrono("bit_alterne_ack_perdu",6.9,[
 ("B",-0.3,"attend le drapeau 0"),
 ("A",-0.4,"M0, drapeau 0"),("msg",-0.4,-1.1,"M0 · 0","ok"),("B",-1.1,"M0 gardé ;\\\\attend maintenant le drapeau 1",G),
 ("ack",-1.2,-1.9,"ACK 0","ok"),
 ("A",-2.1,"M1, drapeau 1"),("msg",-2.1,-2.8,"M1 · 1","ok"),("B",-2.8,"M1 gardé ;\\\\attend maintenant le drapeau 0",G),
 ("ack",-2.9,-3.6,"ACK 1","perdu"),
 ("delai",-2.1,-4.1),("A",-3.4,"délai dépassé",R),
 ("A",-4.1,"M1 renvoyé, drapeau 1"),("msg",-4.1,-4.8,"M1 · 1","ok"),("B",-4.8,"drapeau 1 reçu, mais Bob attend 0 :\\\\doublon jeté, ACK 1 renvoyé",R),
 ("ack",-5.0,-5.7,"ACK 1","ok"),
 ("A",-6.0,"M2, drapeau 0"),
])
# 5. message en retard (délai trop court)
chrono("bit_alterne_retard",6.6,[
 ("B",-0.3,"attend le drapeau 1"),
 ("A",-0.5,"M1, drapeau 1"),("msg",-0.5,-3.6,"M1 · 1","ok",0.22),
 ("delai",-0.5,-1.9),("A",-1.3,"délai dépassé",R),
 ("A",-1.9,"M1 renvoyé, drapeau 1"),("msg",-1.9,-2.6,"M1 · 1","ok",0.75),("B",-2.6,"M1 gardé ;\\\\attend maintenant le drapeau 0",G),
 ("ack",-2.7,-3.4,"ACK 1","ok",0.15),
 ("B",-3.6,"drapeau 1 reçu, mais Bob attend 0 :\\\\le retardataire est jeté",R),
 ("ack",-3.9,-4.6,"ACK 1","ok"),
 ("A",-3.6,"M2, drapeau 0"),("msg",-3.6,-5.6,"M2 · 0","ok",0.8),("B",-5.6,"M2 gardé ;\\\\attend maintenant le drapeau 1",G),
 ("A",-4.6,"ACK 1 en double :\\\\ignoré",R),
])
# 6. limite : retard très long
chrono("bit_alterne_limite",8.3,[
 ("B",-0.3,"attend le drapeau 1"),
 ("A",-0.5,"M1, drapeau 1"),("msg",-0.5,-6.2,"M1 · 1","ok",0.12),
 ("delai",-0.5,-1.9),("A",-1.3,"délai dépassé",R),
 ("A",-1.9,"M1 renvoyé"),("msg",-1.9,-2.6,"M1 · 1","ok",0.75),("B",-2.6,"M1 gardé ;\\\\attend maintenant le drapeau 0",G),
 ("ack",-2.7,-3.4,"ACK 1","ok",0.65),
 ("A",-3.6,"M2, drapeau 0"),("msg",-3.6,-4.3,"M2 · 0","ok",0.8),("B",-4.3,"M2 gardé ;\\\\attend maintenant le drapeau 1",G),
 ("ack",-4.4,-5.1,"ACK 0","ok",0.7),
 ("A",-5.3,"M3, drapeau 1"),("msg",-5.3,-7.6,"M3 · 1","ok",0.85),
 ("B",-6.2,"drapeau 1 reçu, et Bob attend 1 :\\\\le vieux M1 est gardé, en double !",R),
 ("ack",-6.4,-7.1,"ACK 1","ok",0.3),("A",-7.1,"ACK 1 reçu :\\\\Alice croit M3 arrivé",R),
 ("B",-7.6,"drapeau 1 reçu, mais Bob attend 0 :\\\\le vrai M3 est jeté !",R),
])
# corrigé exercice 3 (NSI)
chrono("corrige_c8e3_nsi",8.6,[
 ("B",-0.3,"attend le drapeau 0"),
 ("A",-0.4,"M0 = N, drapeau 0"),("msg",-0.4,-1.1,"M0 · 0","ok"),("B",-1.1,"N gardé ;\\\\attend maintenant le drapeau 1",G),
 ("ack",-1.2,-1.9,"ACK 0","ok"),
 ("A",-2.1,"M1 = S, drapeau 1"),("msg",-2.1,-2.8,"M1 · 1","perdu"),
 ("delai",-2.1,-3.7),("A",-2.9,"délai dépassé",R),
 ("A",-3.7,"M1 renvoyé"),("msg",-3.7,-4.4,"M1 · 1","ok"),("B",-4.4,"S gardé ;\\\\attend maintenant le drapeau 0",G),
 ("ack",-4.5,-5.2,"ACK 1","ok"),
 ("A",-5.4,"M2 = I, drapeau 0"),("msg",-5.4,-6.1,"M2 · 0","ok"),("B",-6.1,"I gardé ;\\\\attend maintenant le drapeau 1",G),
 ("ack",-6.2,-6.9,"ACK 0","perdu"),
 ("delai",-5.4,-7.2),("A",-6.5,"délai dépassé",R),
 ("A",-7.2,"M2 renvoyé"),("msg",-7.2,-7.9,"M2 · 0","ok"),("B",-7.9,"drapeau 0 reçu, mais Bob attend 1 :\\\\jeté ; ACK 0",R),
 ("ack",-8.0,-8.5,"ACK 0","ok"),
])
