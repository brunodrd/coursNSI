"""Produit les .tex des schémas du chapitre XI. Un arbre est None ou (étiquette, gauche, droit)."""
def T(v, g=None, d=None): return (v, g, d)
def ecrire(nom, corps):
    open(nom + ".tex", "w").write("\\input{pre.tex}\n\\begin{document}\n\\begin{tikzpicture}[font=\\sffamily]\n" + corps + "\\end{tikzpicture}\n\\end{document}\n")
def places(a, x0=0, y0=0, dx=1.0, dy=1.35):
    """Abscisse = rang infixe : gauche et droite se voient toujours. Renvoie {chemin: (x, y, étiquette)}."""
    p = {}; k = [0]
    def f(a, c):
        if a is None: return
        f(a[1], c + "g"); p[c] = (x0 + k[0]*dx, y0 - len(c)*dy, a[0]); k[0] += 1; f(a[2], c + "d")
    f(a, ""); return p
def dessin(p, pre="n", styles={}, liens={}, defaut="noeud", feuilles=False):
    s = ""
    for c, (x, y, v) in p.items():
        st = styles.get(c, "feuille" if feuilles and c+"g" not in p and c+"d" not in p else defaut)
        s += f"\\node[{st}] ({pre}{c or 'r'}) at ({x:.2f},{y:.2f}) {{{v}}};\n"
    for c in p:
        if c: s += f"\\draw[{liens.get(c, 'br')}] ({pre}{c[:-1] or 'r'}) -- ({pre}{c});\n"
    return s
ex = T("A", T("B", T("D")), T("C", T("E"), T("F")))

# 1. oiseaux
ecrire("oiseaux_identification", r"""
\node[quest] (r) at (0,0) {Est-ce un\\rapace ?};
\node[rep] (a) at (-2.3,-1.9) {Papangue};
\node[quest] (b) at (2.3,-1.9) {A-t-il deux longues\\plumes à la queue ?};
\node[rep] (c) at (0,-3.9) {Paille-en-queue};
\node[quest] (d) at (4.6,-3.9) {Vit-il seulement à\\la Roche Écrite ?};
\node[rep] (e) at (2.6,-5.8) {Tuit-tuit};
\node[rep] (f) at (6.6,-5.8) {Tec-tec};
\foreach \x/\y/\t in {r/a/oui,r/b/non,b/c/oui,b/d/non,d/e/oui,d/f/non} \draw[br] (\x) -- node[etiq]{\t} (\y);
""")
# 2. vocabulaire
p = places(ex, dx=1.15)
s = ""
for i in range(3): s += f"\\draw[gray!45, densely dotted, thick] (-1,{-1.35*i:.2f}) -- (6.3,{-1.35*i:.2f}); \\node[note, anchor=east] at (-1.1,{-1.35*i:.2f}) {{niveau {i+1}}};\n"
s += dessin(p, feuilles=True)
x, y, _ = p[""]
s += f"\\node[titre, text=accent, anchor=west, fill=white] at ({x+.65:.2f},{y+.0:.2f}) {{racine}};\n\\node[titre, text=vert, anchor=west, fill=white] at (6.4,-2.7) {{feuilles}};\n"
ecrire("arbre_six_noeuds", s)
# 3. sous-arbres
p = places(ex, dx=1.15)
s = dessin(p) + r"""\begin{scope}[on background layer]
\node[cadre, fit=(ng)(ngg), inner sep=7pt] (G) {}; \node[cadre, fit=(nd)(ndg)(ndd), inner sep=7pt] (D) {};
\end{scope}
\node[note, below=1mm of G] {sous-arbre\\gauche de A}; \node[note, below=1mm of D] {sous-arbre\\droit de A};
"""
ecrire("arbre_sous_arbres", s)
# 4. gauche ou droite
s = dessin(places(T("A", T("B")), dx=1.1), "u") + dessin(places(T("A", None, T("B")), x0=4.2, dx=1.1), "v")
s += r"\node[note] at (.55,-2.35) {B est le fils gauche\\ \texttt{Noeud("+'"A", Noeud("B"))'+r"}};\node[note] at (4.9,-2.35) {};" 
s = dessin(places(T("A", T("B")), dx=1.1), "u") + dessin(places(T("A", None, T("B")), x0=5.2, dx=1.1), "v")
s += "\\node[note] at (.55,-2.25) {B est le fils \\textbf{gauche} de A};\n\\node[note] at (5.75,-2.25) {B est le fils \\textbf{droit} de A};\n"
ecrire("gauche_ou_droite", s)
# 5. mêmes hauteurs
fil = T("A", T("B", None, T("C")))
comp = T("A", T("B", T("D"), T("E")), T("C", T("F"), T("G")))
s = dessin(places(fil, dx=.9), "u") + dessin(places(comp, x0=5, dx=.95), "v")
s += "\\node[note] at (.9,-3.75) {arbre filiforme\\\\3 nœuds, hauteur 3};\n\\node[note] at (7.85,-3.75) {tous les niveaux sont remplis\\\\$1+2+4=7$ nœuds, hauteur 3};\n"
ecrire("meme_hauteur", s)
# 6. références : trois cases valeur | gauche | droit
def obj(n, x, y, v, g, d):
    o = f"\\node[draw=trait,very thick,fill=valcol,minimum width=11mm,minimum height=7mm,font=\\sffamily\\bfseries] ({n}v) at ({x},{y}) {{{v}}};\n"
    for k, c, dx in (("g", g, -.65), ("d", d, .65)):
        o += f"\\node[draw=trait,very thick,fill=refcol,minimum width=13mm,minimum height=7mm,inner sep=0pt,font=\\sffamily\\scriptsize] ({n}{k}) at ({x+dx},{y-.7}) {{{'None' if c is None else ''}}};\n"
    return o
s = "\\node[font=\\ttfamily\\bfseries, text=accent] (var) at (1.3,.05) {a};\n"
s += obj("A", 4.3, 0, "A", 1, 1) + obj("B", 1.6, -2.3, "B", 1, None) + obj("C", 7.0, -2.3, "C", 1, 1) + obj("D", .2, -4.6, "D", None, None) + obj("E", 5.4, -4.6, "E", None, None) + obj("F", 8.6, -4.6, "F", None, None)
s += "\\draw[arc] (var) -- (Av);\n"
for a, b in (("Ag","Bv"),("Ad","Cv"),("Bg","Dv"),("Cg","Ev"),("Cd","Fv")): s += f"\\fill[trait] ({a}) circle (2pt); \\draw[arc] ({a}.center) -- ({b}.north);\n"
s += "\\node[note, anchor=west] at (5.2,.05) {valeur};\n\\node[note, anchor=west] at (5.75,-.7) {gauche | droit};\n"
ecrire("noeuds_references", s)
# 7. les trois passages
p = places(ex, dx=1.35, dy=1.6); r = .66
pts = []; dots = ""
def tour(c):
    global dots
    if c not in p: return
    x, y, _ = p[c]
    pts.append((x-r, y)); dots += f"\\fill[trait] ({x-r:.2f},{y:.2f}) circle (2.6pt);\n"
    tour(c+"g"); pts.append((x, y-r)); dots += f"\\fill[vert] ({x-.09:.2f},{y-r-.09:.2f}) rectangle ++(.18,.18);\n"
    tour(c+"d")
    if c+"d" in p: pts.append((p[c+"d"][0]+.25, p[c+"d"][1]+.8))
    pts.append((x+r, y)); dots += f"\\fill[accent] ({x+r-.12:.2f},{y-.09:.2f}) -- ++(.24,0) -- ++(-.12,.22) -- cycle;\n"
tour("")
x, y, _ = p[""]
s = dessin(p) + f"\\draw[gray, thick, densely dashed, -{{Stealth[length=2.5mm]}}] plot[smooth, tension=.55] coordinates {{({x-1.1:.2f},{y+.75:.2f}) " + " ".join(f"({a:.2f},{b:.2f})" for a, b in pts) + f" ({x+1.1:.2f},{y+.75:.2f})}};\n" + dots
s += r"""\node[note, anchor=east] at (""" + f"{x-1.15:.2f},{y+.75:.2f}" + r""") {départ};
\begin{scope}[shift={(-.9,-4.75)}]
\fill[trait] (0,0) circle (2.6pt); \node[note, anchor=west] at (.15,0) {à gauche du nœud : \textbf{préfixe}};
\fill[vert] (-.09,-.59) rectangle ++(.18,.18); \node[note, anchor=west] at (.15,-.5) {sous le nœud : \textbf{infixe}};
\fill[accent] (-.12,-1.09) -- ++(.24,0) -- ++(-.12,.22) -- cycle; \node[note, anchor=west] at (.15,-1) {à droite du nœud : \textbf{suffixe}};
\end{scope}
"""
ecrire("trois_passages", s)
# 8. largeur
p = places(ex, dx=1.15)
s = "\\begin{scope}[on background layer]\n"
for i, (u, v) in enumerate(((p[""][0], p[""][0]), (p["g"][0], p["d"][0]), (p["gg"][0], p["dd"][0]))):
    s += f"\\draw[refcol, line width=11mm, line cap=round] ({u-.01:.2f},{-1.35*i:.2f}) -- ({v+.01:.2f},{-1.35*i:.2f});\n"
s += "\\end{scope}\n" + dessin(p)
for i, c in enumerate(("", "g", "d", "gg", "dg", "dd")):
    a, b, _ = p[c]; s += f"\\node[numero, fill=white, draw=accent, circle, inner sep=1.2pt] at ({a+.42:.2f},{b+.4:.2f}) {{{i+1}}};\n"
ecrire("parcours_largeur_arbre", s)

# --- ABR ---
abr = T(20, T(10, T(5), T(15)), T(25, T(21), T(26)))
ecrire("abr_sept_cles", dessin(places(abr, dx=1.0)) + r"""\begin{scope}[on background layer]
\node[cadre, fit=(ng)(ngg)(ngd), inner sep=6pt] (G) {}; \node[cadre, fit=(nd)(ndg)(ndd), inner sep=6pt] (D) {};
\end{scope}
\node[note, below=1mm of G] {clés plus petites\\que 20}; \node[note, below=1mm of D] {clés plus grandes\\que 20};
""")
faux = T(20, T(10, T(5), T(22)), T(25))
p = places(faux, dx=1.1)
ecrire("faux_abr", dessin(p, styles={"gd": "chemin"}) + r"\node[note, text=accent, anchor=west] at (3.0,-2.7) {22 est plus grand que 20,\\mais il est à gauche de 20};"+"\n")
p = places(abr, dx=1.0)
gr = {c: "gris" for c in ("d", "dg", "dd", "gg")}; lg = {c: "brg" for c in gr}
ecrire("recherche_15", dessin(p, styles={**gr, "": "chemin", "g": "chemin", "gd": "chemin"}, liens={**lg, "g": "brc", "gd": "brc"})
  + "\\node[note, text=accent, anchor=west] at (3.6,.25) {$15<20$ : à gauche};\n\\node[note, text=accent, anchor=east] at (.35,-1.35) {$15>10$ : à droite};\n\\node[note, text=accent] at (2,-3.4) {trouvé};\n")
abr2 = T(20, T(10, T(5), T(15, T(12))), T(25, T(21), T(26)))
p = places(abr2, dx=1.0)
gr = {c: "gris" for c in ("d", "dg", "dd", "gg")}; lg = {c: "brg" for c in gr}
ecrire("insertion_12", dessin(p, styles={**gr, "": "chemin", "g": "chemin", "gd": "chemin", "gdg": "neuf"}, liens={**lg, "g": "brc", "gd": "brc", "gdg": "brc"})
  + "\\node[note, text=accent, anchor=west] at (4.6,.25) {$12<20$ : à gauche};\n\\node[note, text=accent, anchor=east] at (.35,-1.35) {$12>10$ : à droite};\n\\node[note, text=accent, anchor=west] at (3.6,-3.5) {$12<15$ : à gauche};\n\\node[note, text=vert, anchor=west] at (2.6,-4.2) {place vide : nouveau nœud};\n")
def fil(l): return None if not l else T(l[0], None, fil(l[1:]))
ecrire("deux_ordres_insertion", dessin(places(abr, y0=-1.2, dx=.92), "u", ) + dessin(places(fil([5,10,15,20,21,25,26]), x0=7.0, dx=.85, dy=.95), "v")
  + "\\node[note] at (2.76,-5.0) {ordre 20, 10, 25, 5, 15, 21, 26\\\\hauteur 3};\n\\node[note] at (9.0,-6.75) {ordre croissant\\\\hauteur 7};\n")
# --- exercices ---
treize = T(1, T(2, T(4), T(5)), T(3, T(6, T(8, T(10), T(11)), T(9, T(12), T(13))), T(7)))
ecrire("exo_treize_noeuds", dessin(places(treize, dx=.95)))
sept = T("A", T("B", T("D", None, T("G")), T("E")), T("C", T("F")))
ecrire("exo_sept_noeuds", dessin(places(sept, dx=1.05)))
expr = T("$-$", T("$\\times$", T("$+$", T(7), T(3)), T(4)), T("$+$", T(6), T(5)))
ecrire("exo_expression", dessin(places(expr, dx=1.0)))
a1 = T(12, T(7, T(3), T(9)), T(18, None, T(21)))
a2 = T(12, T(7, T(3), T(14)), T(18))
a3 = T(12, None, T(18, T(15, None, T(16))))
s = dessin(places(a1, dx=.8), "u") + dessin(places(a2, x0=5.6, dx=.85), "v") + dessin(places(a3, x0=10.3, dx=.85), "w")
s += "\\node[titre] at (2.0,-5.0) {Arbre 1};\\node[titre] at (7.2,-5.0) {Arbre 2};\\node[titre] at (11.5,-5.0) {Arbre 3};\n"
ecrire("exo_abr_ou_non", s)
neuf = T(7, T(5, T(2), T(6)), T(10, T(8), T(12, T(11), T(13))))
ecrire("exo_abr_neuf_cles", dessin(places(neuf, dx=1.0)))
# --- section 1 du cours 1 : exemples de hiérarchies ---
ecrire("dossiers_en_arbre", r"""
\tikzset{dos/.style={quest, font=\sffamily\small\bfseries, minimum width=13mm, minimum height=7mm}}
\node[dos] (r) at (2.6,0) {/};
\node[dos] (e) at (.6,-1.5) {etc}; \node[dos] (h) at (4.6,-1.5) {home};
\node[dos] (a) at (2.6,-3) {alice}; \node[dos] (b) at (4.6,-3) {bob}; \node[dos] (c) at (6.6,-3) {chloe};
\foreach \x/\y in {r/e,r/h,h/a,h/b,h/c} \draw[br] (\x) -- (\y);
""")
ecrire("calcul_en_arbre", dessin(places(T("$\\times$", T("$+$", T(7), T(3)), T(4)), dx=1.1)))
# --- C11E2, exercice 12 ---
tunnel = T(140, T(125, T(148, T(132)), T(119, T(123), T(135))), T(110, T(127, None, T(98)), T(116)))
ecrire("exo_tunnel_creux", dessin(places(tunnel, dx=1.05)))
