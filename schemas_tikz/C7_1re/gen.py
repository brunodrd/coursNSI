"""Génère les sources TikZ des schémas du chapitre VII de Première."""
from math import dist, sqrt

W = 1.0  # largeur d'une case (cm)


def doc(body):
    return ("\\documentclass[tikz, border=6pt]{standalone}\n\\input{pre}\n"
            "\\begin{document}\n\\begin{tikzpicture}[font=\\sffamily]\n"
            + body.replace("BRACEDECO", "decorate, decoration={brace, amplitude=5pt}") + "\n\\end{tikzpicture}\n\\end{document}\n")


def row(t, y, styles=None, x0=0.0, indices=False, prefix="c", label=None, w=W):
    """Une ligne de cases ; styles : dict indice -> style."""
    styles = styles or {}
    s = []
    for i, v in enumerate(t):
        st = styles.get(i, "case")
        s.append(f"\\node[{st}, minimum width={w*10:.0f}mm] ({prefix}{i}) at ({x0 + i*w:.2f},{y:.2f}) {{{v}}};")
        if indices:
            s.append(f"\\node[ind] at ({x0 + i*w:.2f},{y-0.62:.2f}) {{{i}}};")
    if label:
        s.append(f"\\node[etiq, anchor=east] at ({x0 - 0.7*w:.2f},{y:.2f}) {{{label}}};")
    return "\n".join(s)


def save(nom, body):
    with open(nom + ".tex", "w", encoding="utf8") as f:
        f.write(doc(body))


# ---------------------------------------------------------------- C7C1
T = [12, 7, 25, 3, 18, 9]


def recherche_occurrence():
    b = [row(T, 0, {3: "cle"}, indices=True)]
    b.append("\\node[etiq, anchor=east] at (-0.8,0) {\\texttt{t}};")
    for i in range(4):
        ok = i == 3
        col = "accent" if ok else "trait"
        sym = "=" if ok else "$\\neq$"
        lab = f"{T[i]} = 3" if ok else "$\\neq$ 3"
        b.append(f"\\draw[{'flecheR' if ok else 'fleche'}] ({i},1.4) -- (c{i}.north);")
        b.append(f"\\node[font=\\sffamily\\small, text={col}] at ({i},1.75) {{{lab}}};")
    b.append("\\node[note, anchor=west] at (4.6,1.6) {4 comparaisons :\\\\on s'arrête, on renvoie \\texttt{True}};")
    b.append("\\node[note, anchor=west] at (3.6,-1.15) {cases 4 et 5 jamais examinées};")
    b.append("\\draw[gray, BRACEDECO, thick] (5.45,-0.75) -- (3.55,-0.75);")
    save("recherche_occurrence", "\n".join(b))


def recherche_absente():
    b = [row(T, 0, indices=True)]
    b.append("\\node[etiq, anchor=east] at (-0.8,0) {\\texttt{t}};")
    for i in range(6):
        b.append(f"\\draw[fleche] ({i},1.4) -- (c{i}.north);")
        b.append(f"\\node[font=\\sffamily\\small] at ({i},1.75) {{$\\neq$ 5}};")
    b.append("\\draw[gray, BRACEDECO, thick] (-0.5,2.1) -- (5.5,2.1) node[midway, above=3pt, note] {6 comparaisons pour un tableau de 6 éléments};")
    b.append("\\node[note, anchor=west] at (6.0,0) {fin du parcours :\\\\on renvoie \\texttt{False}};")
    save("recherche_absente", "\n".join(b))


def maximum_invariant():
    st = {0: "trie", 1: "trie", 2: "trie", 3: "cle"}
    b = [row(T, 0, st, indices=True)]
    b.append("\\node[etiq, anchor=east] at (-0.8,0) {\\texttt{t}};")
    b.append("\\draw[vert, BRACEDECO, very thick] (-0.5,0.6) -- (2.5,0.6) node[midway, above=4pt, font=\\sffamily\\small, text=vert, align=center] {déjà examinés\\\\le plus grand : 25};")
    b.append("\\draw[flecheR] (3,1.9) node[above, text=accent, font=\\sffamily\\small] {\\texttt{i = 3}} -- (c3.north);")
    b.append("\\node[boite, fill=refcol, anchor=west] (m) at (6.0,0) {\\texttt{maxi = 25}};")
    b.append("\\node[note, anchor=north] at (2.9,-1.0) {Avant chaque tour : \\texttt{maxi} est le plus grand des éléments déjà examinés.};")
    save("maximum_invariant", "\n".join(b))


# ---------------------------------------------------------------- C7C2
def piece(x, y, v, nom):
    r = 0.42 if v >= 10 else 0.36
    fill = "refcol" if v < 5 else "valcol"
    return (f"\\node[draw=trait, thick, circle, fill={fill}, minimum size={2*r}cm, inner sep=0pt, "
            f"font=\\sffamily\\small\\bfseries] ({nom}) at ({x:.2f},{y:.2f}) {{{v}}};")


def glouton_rendu_38():
    etapes = [(38, 20, "le billet"), (18, 10, "le billet"), (8, 5, "le billet"), (3, 2, "la pièce"), (1, 1, "la pièce")]
    b = ["\\node[etiq, font=\\sffamily\\small\\bfseries] at (0,0.9) {Reste à rendre};",
         "\\node[etiq, font=\\sffamily\\small\\bfseries, align=center] at (4.9,0.9) {Choix glouton};",
         "\\node[etiq, font=\\sffamily\\small\\bfseries] at (11.6,0.9) {Après le rendu};"]
    for k, (reste, p, nom) in enumerate(etapes):
        y = -1.15 * k
        b.append(f"\\node[boite, minimum width=16mm] (r{k}) at (0,{y:.2f}) {{{reste} €}};")
        b.append(f"\\node[note, anchor=west, text=trait] at (1.1,{y:.2f}) {{on choisit la plus grande valeur $\\leq$ {reste} € :}};")
        b.append(piece(7.55, y, p, f"p{k}"))
        b.append(f"\\node[note, anchor=west, text=trait] at (8.2,{y:.2f}) {{on rend {nom} de {p} € :}};")
        b.append(f"\\node[note, anchor=west, text=trait] at (8.2,{y-0.4:.2f}) {{il reste {reste} $-$ {p} = {reste-p} €}};")
    b.append("\\node[boite, fill=vertclair, minimum width=16mm] at (0,-5.75) {0 €};")
    b.append("\\node[etiq, anchor=west] at (1.1,-5.75) {plus rien à rendre : 5 billets et pièces, 20 + 10 + 5 + 2 + 1 = 38 €};")
    save("glouton_rendu_38", "\n".join(b))


def glouton_monnaie_contre_exemple():
    b = ["\\node[etiq, anchor=west] at (-0.5,1.2) {Pièces disponibles : 1, 3 et 4. Somme à rendre : 6.};"]
    b.append("\\node[etiq, anchor=west, text=accent] at (-0.5,0.2) {\\textbf{Glouton}};")
    b.append(piece(2.6, 0.2, 4, "a") + piece(3.5, 0.2, 1, "b") + piece(4.3, 0.2, 1, "c"))
    b.append("\\node[note, anchor=west] at (5.0,0.2) {4, puis 1, puis 1 : 3 pièces};")
    b.append("\\node[etiq, anchor=west, text=vert] at (-0.5,-1.0) {\\textbf{Optimal}};")
    b.append(piece(2.6, -1.0, 3, "d") + piece(3.5, -1.0, 3, "e"))
    b.append("\\node[note, anchor=west] at (5.0,-1.0) {3 et 3 : 2 pièces};")
    save("glouton_monnaie_contre_exemple", "\n".join(b))


P = {"O": (0, 0), "A": (2, 1), "B": (-3, 0), "C": (-4, 3), "D": (6, 1), "E": (7, 3)}


def chemin_panel(ordre, x0, titre, col, sc=0.62):
    b = [f"\\begin{{scope}}[xshift={x0}cm]"]
    b.append(f"\\node[etiq, text={col}] at ({1.5*sc:.2f},{4.3*sc:.2f}) {{\\textbf{{{titre}}}}};")
    for a, c in zip(ordre, ordre[1:]):
        (x1, y1), (x2, y2) = P[a], P[c]
        b.append(f"\\draw[{col}, very thick, -{{Stealth[length=2.5mm]}}, shorten >=5pt, shorten <=5pt] "
                 f"({x1*sc:.2f},{y1*sc:.2f}) -- ({x2*sc:.2f},{y2*sc:.2f});")
    for k, (x, y) in P.items():
        f = "refcol" if k == "O" else "valcol"
        b.append(f"\\node[draw=trait, thick, circle, fill={f}, inner sep=1.5pt, minimum size=5mm, font=\\sffamily\\small] at ({x*sc:.2f},{y*sc:.2f}) {{{k}}};")
    L = sum(dist(P[a], P[c]) for a, c in zip(ordre, ordre[1:]))
    b.append(f"\\node[note] at ({1.5*sc:.2f},{-1.3*sc:.2f}) {{{'–'.join(ordre)} : longueur {L:.1f}}};".replace(".", ",", 1) if False else
             f"\\node[note] at ({1.5*sc:.2f},{-1.3*sc:.2f}) {{{' – '.join(ordre)}\\quad longueur totale $\\approx$ {str(round(L,1)).replace('.', '{,}')}}};")
    b.append("\\end{scope}")
    return "\n".join(b)


def glouton_chemin():
    b = [chemin_panel(["O", "A", "D", "E", "B", "C"], 0, "Glouton : le plus proche d'abord", "accent")]
    b.append(chemin_panel(["O", "B", "C", "A", "D", "E"], 8.4, "Meilleur parcours", "vert"))
    save("glouton_chemin", "\n".join(b))


def carres(sq, x0, titre, col, u=0.42):
    b = [f"\\begin{{scope}}[xshift={x0}cm]"]
    for (x, y, s) in sq:
        b.append(f"\\fill[valcol] ({x*u:.2f},{-y*u:.2f}) rectangle ({(x+s)*u:.2f},{-(y+s)*u:.2f});")
    b.append(f"\\draw[gray!55, very thin] (0,0) grid[step={u}] ({13*u:.2f},{-11*u:.2f});")
    for (x, y, s) in sq:
        b.append(f"\\draw[trait, thick] ({x*u:.2f},{-y*u:.2f}) rectangle ({(x+s)*u:.2f},{-(y+s)*u:.2f});")
        b.append(f"\\node[font=\\sffamily\\small, fill=valcol, inner sep=1.5pt] at ({(x+s/2)*u:.2f},{-(y+s/2)*u:.2f}) {{{s}}};" if s > 1 else "")
    b.append(f"\\draw[trait, very thick] (0,0) rectangle ({13*u:.2f},{-11*u:.2f});")
    b.append(f"\\node[etiq, text={col}] at ({6.5*u:.2f},0.45) {{\\textbf{{{titre}}}}};")
    b.append("\\end{scope}")
    return "\n".join(b)


def glouton_carres():
    g = [(0, 0, 11)] + [(11, 2*k, 2) for k in range(5)] + [(11, 10, 1), (12, 10, 1)]
    o = [(0, 0, 7), (7, 0, 6), (7, 6, 1), (8, 6, 5), (0, 7, 4), (4, 7, 4)]
    b = [carres(g, 0, "Glouton : 8 carrés", "accent"), carres(o, 6.9, "Optimal : 6 carrés", "vert")]
    b.append("\\node[note] at (2.73,-5.05) {rectangle 13 $\\times$ 11};")
    save("glouton_carres", "\n".join(b))


OBJ = [("A", 13, 700), ("B", 12, 500), ("C", 8, 200), ("D", 10, 300), ("E", 14, 600), ("F", 18, 800)]


def sac(pris, y, titre, col, u=0.3):
    b = [f"\\node[etiq, anchor=east, text={col}, align=right] at (-0.2,{y-0.45:.2f}) {{\\textbf{{{titre}}}}};"]
    x = 0
    for nom in pris:
        m, v = next((o[1], o[2]) for o in OBJ if o[0] == nom)
        b.append(f"\\draw[trait, thick, fill=valcol] ({x*u:.2f},{y:.2f}) rectangle ({(x+m)*u:.2f},{y-0.9:.2f});")
        b.append(f"\\node[font=\\sffamily\\small, align=center] at ({(x+m/2)*u:.2f},{y-0.45:.2f}) {{{nom} : {m} kg\\\\{v} €}};")
        x += m
    b.append(f"\\draw[gray, dashed] ({x*u:.2f},{y:.2f}) rectangle ({40*u:.2f},{y-0.9:.2f});")
    tot = sum(o[2] for o in OBJ if o[0] in pris)
    b.append(f"\\node[note, anchor=west] at ({40*u+0.2:.2f},{y-0.45:.2f}) {{{x} kg\\\\{tot} €}};")
    return "\n".join(b)


def sac_a_dos_glouton():
    b = [f"\\draw[trait, very thick] (0,0.3) -- (0,-3.2); \\draw[trait, very thick] ({40*0.3},0.3) -- ({40*0.3},-3.2);"]
    b.append(f"\\node[note] at ({20*0.3},0.55) {{capacité du sac : 40 kg}};")
    b.append(sac(["A", "F", "C"], 0, "Glouton", "accent"))
    b.append(sac(["A", "E", "B"], -1.6, "Optimal", "vert"))
    save("sac_a_dos_glouton", "\n".join(b))


# ---------------------------------------------------------------- C7C3 / C7C4
def tri_selection_etapes():
    t = [3, 4, 1, 7, 2]
    b = []
    y = 0
    for i in range(len(t)):
        st = {j: "trie" for j in range(i)}
        if i < len(t) - 1:
            k = min(range(i, len(t)), key=lambda j: t[j])
            st[k] = "cle"
        else:
            st[i] = "trie"
        b.append(row(t, y, st, prefix=f"r{i}c", label=f"\\texttt{{i = {i}}}" if i < len(t) - 1 else "fin", indices=(i == 0)))
        if i < len(t) - 1:
            if k != i:
                b.append(f"\\draw[flecheR, <->, >={{Stealth[length=2.5mm]}}] ($(r{i}c{i}.north)+(0.1,0)$) to[bend left=60, looseness={1.6 if k - i == 1 else 1}] ($(r{i}c{k}.north)-(0.1,0)$);")
                b.append(f"\\node[note, anchor=west] at (5.0,{y:.2f}) {{minimum {t[k]} (indice \\texttt{{k = {k}}}) : on échange {t[i]} et {t[k]}}};")
            else:
                b.append(f"\\node[note, anchor=west] at (5.0,{y:.2f}) {{minimum {t[k]} (indice \\texttt{{k = {k}}}) : déjà en place}};")
            t[i], t[k] = t[k], t[i]
        else:
            b.append(f"\\node[note, anchor=west] at (5.0,{y:.2f}) {{tableau trié}};")
        y -= 2.15 if i == 0 else 1.35
    save("tri_selection_etapes", "\n".join(b))


def zones(nom, gauche, droite, note_g, note_d, n=9, i=4):
    b = []
    for j in range(n):
        st = "trie" if j < i else "case"
        lab = f"\\texttt{{{j}}}" if j in (0,) else ""
        b.append(f"\\node[{st}, minimum width=10mm] (z{j}) at ({j},0) {{}};")
    b.append(f"\\node[ind] at (0,-0.62) {{0}}; \\node[ind] at ({i},-0.62) {{i}}; \\node[ind] at ({i-1},-0.62) {{i-1}}; \\node[ind] at ({n-1},-0.62) {{n-1}};")
    b.append(f"\\draw[vert, BRACEDECO, very thick] (-0.5,0.6) -- ({i-0.5},0.6) node[midway, above=4pt, font=\\sffamily\\small, text=vert, align=center] {{{gauche}}};")
    b.append(f"\\draw[trait, BRACEDECO, very thick] ({i-0.5},0.6) -- ({n-0.5},0.6) node[midway, above=4pt, font=\\sffamily\\small, align=center] {{{droite}}};")
    b.append(f"\\node[note, anchor=north west, text width=3.6cm] at (-0.5,-1.0) {{{note_g}}};")
    b.append(f"\\node[note, anchor=north west, text width=4.6cm] at ({i-0.5+0.2},-1.0) {{{note_d}}};")
    save(nom, "\n".join(b))


def tri_insertion_une_etape():
    # t = [2, 5, 7, 9, 4, 8], i = 4, clé 4
    t = [2, 5, 7, 9, 4, 8]
    b = [row(t, 0, {0: "trie", 1: "trie", 2: "trie", 3: "trie", 4: "cle"}, indices=True, prefix="a", label="avant")]
    b.append("\\node[boite, fill=refcol, draw=accent] (k) at (4,1.6) {\\texttt{cle = 4}};")
    b.append("\\draw[flecheR] (a4.north) -- (k.south);")
    t2 = [2, 5, 5, 7, 9, 8]
    b.append(row(t2, -2.0, {0: "trie", 1: "hors", 2: "trie", 3: "trie", 4: "trie"}, prefix="b", label="décalages"))
    b.append("\\node[note, anchor=north] at (1,-2.5) {ancienne valeur,\\\\sera écrasée};")
    for j in (3, 2, 1):
        b.append(f"\\draw[fleche] (a{j}.south) to[bend right=0] (b{j+1}.north);")
    b.append("\\node[note, anchor=west] at (6.0,-1.0) {9, 7, 5 sont plus grands\\\\que 4 : chacun est décalé\\\\d'une case vers la droite};")
    t3 = [2, 4, 5, 7, 9, 8]
    b.append(row(t3, -4.2, {0: "trie", 1: "cle", 2: "trie", 3: "trie", 4: "trie"}, prefix="c", label="après"))
    b.append("\\node[note, anchor=west] at (6.0,-4.2) {2 n'est pas plus grand que 4 :\\\\on dépose 4 dans la case 1};")
    save("tri_insertion_une_etape", "\n".join(b))


def tri_insertion_etapes():
    t = [3, 4, 1, 7, 2]
    b = []
    y = 0
    b.append(row(t, y, {0: "trie"}, prefix="r0c", label="départ", indices=True))
    b.append(f"\\node[note, anchor=west] at (5.0,{y:.2f}) {{\\texttt{{t[0]}} seul est trié}};")
    y -= 1.45
    for i in range(1, len(t)):
        cle = t[i]
        j = i - 1
        dec = 0
        while j >= 0 and t[j] > cle:
            t[j+1] = t[j]; j -= 1; dec += 1
        t[j+1] = cle
        st = {k: "trie" for k in range(i+1)}
        st[j+1] = "cle"
        b.append(row(t, y, st, prefix=f"r{i}c", label=f"\\texttt{{i = {i}}}"))
        txt = {0: "aucun décalage", 1: "1 décalage"}.get(dec, f"{dec} décalages")
        b.append(f"\\node[note, anchor=west] at (5.0,{y:.2f}) {{on insère {cle} : {txt}}};")
        y -= 1.25
    save("tri_insertion_etapes", "\n".join(b))


def insertion_pire_cas():
    b = []
    t = [5, 4, 3, 2, 1]
    y = 0
    b.append(row(t, y, {0: "trie"}, prefix="r0c", label="départ", indices=True))
    y -= 1.45
    for i in range(1, 5):
        cle = t[i]; j = i - 1; dec = 0
        while j >= 0 and t[j] > cle:
            t[j+1] = t[j]; j -= 1; dec += 1
        t[j+1] = cle
        st = {k: "trie" for k in range(i+1)}; st[0] = "cle"
        b.append(row(t, y, st, prefix=f"r{i}c", label=f"\\texttt{{i = {i}}}"))
        b.append(f"\\node[note, anchor=west] at (5.0,{y:.2f}) {{{cle} remonte au début : {dec} décalage{'s' if dec > 1 else ''}}};")
        y -= 1.25
    b.append(f"\\node[etiq, anchor=west] at (-1.4,{y+0.25:.2f}) {{Total : 1 + 2 + 3 + 4 = 10 décalages}};")
    save("insertion_pire_cas", "\n".join(b))


def somme_escalier():
    n = 6
    u = 0.6
    b = []
    for c in range(n):  # colonne c : hauteur bleue n-1-c
        h = n - 1 - c
        for r in range(n - 1):
            fill = "valcol" if r < h else "refcol"
            b.append(f"\\draw[trait, fill={fill}] ({c*u:.2f},{r*u:.2f}) rectangle ({(c+1)*u:.2f},{(r+1)*u:.2f});")
    for c in range(n - 1):
        b.append(f"\\node[font=\\sffamily\\small] at ({(c+0.5)*u:.2f},{-0.3:.2f}) {{{n-1-c}}};")
    b.append(f"\\draw[gray, BRACEDECO, thick] ({-0.15:.2f},0) -- ({-0.15:.2f},{(n-1)*u:.2f}) node[midway, left=4pt, note] {{$n-1 = 5$}};")
    b.append(f"\\draw[gray, BRACEDECO, thick] (0,{(n-1)*u+0.15:.2f}) -- ({n*u:.2f},{(n-1)*u+0.15:.2f}) node[midway, above=4pt, note] {{$n = 6$}};")
    b.append(f"\\node[note, anchor=west, text width=6.3cm] at ({n*u+0.5:.2f},{(n-1)*u/2:.2f}) {{Cases bleues : $5+4+3+2+1$.\\\\Les cases orange forment le même escalier, retourné.\\\\Les deux escaliers remplissent un rectangle de $6 \\times 5 = 30$ cases : un escalier compte $30 / 2 = 15$ cases.}};")
    save("somme_escalier", "\n".join(b))


# ---------------------------------------------------------------- C7C5
D = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]


def dicho_rows(x, nom, titre_fin):
    b = []
    g, d = 0, len(D) - 1
    y = 0
    k = 0
    while g <= d:
        m = (g + d) // 2
        st = {j: ("case" if g <= j <= d else "hors") for j in range(len(D))}
        st[m] = "cle"
        b.append(row(D, y, st, prefix=f"r{k}c", label=f"tour {k+1}"))
        if k == 0:
            b.extend(f"\\node[ind] at ({j},0.62) {{{j}}};" for j in range(len(D)))
        if D[m] == x:
            res = f"\\texttt{{t[{m}]}} = {x} : trouvé, on renvoie {m}"
        elif D[m] < x:
            res = f"{D[m]} < {x} : on garde la droite, \\texttt{{g = {m+1}}}"
        else:
            res = f"{D[m]} > {x} : on garde la gauche, \\texttt{{d = {m-1}}}"
        b.append(f"\\node[note, anchor=north] at ({(len(D)-1)/2:.2f},{y-0.5:.2f}) {{\\texttt{{g = {g}}}, \\texttt{{d = {d}}}, \\texttt{{m = {m}}}\\quad {res}}};")
        if D[m] == x:
            break
        if D[m] < x:
            g = m + 1
        else:
            d = m - 1
        y -= 1.7
        k += 1
    else:
        b.append(f"\\node[etiq, anchor=north] at ({(len(D)-1)/2:.2f},{y+0.6:.2f}) {{\\texttt{{g = {g}}} > \\texttt{{d = {d}}} : zone vide, {titre_fin}}};")
    save(nom, "\n".join(b))


def dichotomie_trois_cas():
    t = ["", "", "", "", "$t[m]$", "", "", "", ""]
    b = [row(t, 0, {4: "cle"}, prefix="c")]
    b.append("\\node[ind] at (0,-0.62) {g}; \\node[ind] at (4,-0.62) {m}; \\node[ind] at (8,-0.62) {d};")
    b.append("\\draw[trait, BRACEDECO, very thick] (-0.5,0.6) -- (3.5,0.6) node[midway, above=4pt, etiq] {si $x < t[m]$ : on cherche ici\\\\(nouvelle borne $d = m-1$)};")
    b.append("\\draw[trait, BRACEDECO, very thick] (4.5,0.6) -- (8.5,0.6) node[midway, above=4pt, etiq] {si $x > t[m]$ : on cherche ici\\\\(nouvelle borne $g = m+1$)};")
    b.append("\\node[etiq, text=accent] at (4,-1.3) {si $x = t[m]$ : trouvé};")
    save("dichotomie_trois_cas", "\n".join(b))


def dichotomie_variant():
    b = []
    tailles = [10, 5, 2, 1, 0]
    u = 0.6
    for k, s in enumerate(tailles):
        y = -0.7 * k
        b.append(f"\\node[etiq, anchor=east] at (-0.2,{y:.2f}) {{tour {k+1}}};" if s else f"\\node[etiq, anchor=east] at (-0.2,{y:.2f}) {{fin}};")
        if s:
            for c in range(s):
                b.append(f"\\draw[trait, thick, fill=valcol] ({c*u:.2f},{y-0.25:.2f}) rectangle ({(c+1)*u:.2f},{y+0.25:.2f});")
        gd = [(0, 9), (5, 9), (5, 6), (6, 6), (7, 6)][k]
        b.append(f"\\node[note, anchor=west] at ({max(s*u, 0)+0.2:.2f},{y:.2f}) {{\\texttt{{g = {gd[0]}}}, \\texttt{{d = {gd[1]}}} : $d - g + 1 = {s}$}};")
    b.append("\\node[note, anchor=west, text width=4.2cm] at (8.6,-1.2) {À chaque tour, la zone de recherche perd au moins la moitié de ses cases (la case du milieu est éliminée elle aussi).};")
    save("dichotomie_variant", "\n".join(b))


# ---------------------------------------------------------------- C7C6
PERSO = [("Agravain", 4, 15, "C"), ("Bohort", 6, 18, "C"), ("Clovis", 3, 11, "C"),
         ("Dagonet", 8, 14, "C"), ("Ector", 7, 10, "C"), ("Fergus", 11, 16, "C"),
         ("Gauvain", 14, 6, "F"), ("Hector", 12, 4, "F"), ("Ivain", 16, 9, "F"),
         ("Jaufré", 10, 7, "F"), ("Kay", 17, 4, "F"), ("Lionel", 13, 9, "F"),
         ("Merlin", 9, 11, "F")]
X = (10, 12)


def nuage(u=0.36, x0=0, rayon=None, titre=None, noms=True, axes=True, marque=X):
    b = [f"\\begin{{scope}}[xshift={x0}cm]"]
    if axes:
        b.append(f"\\draw[gray!40] (0,0) grid[step={2*u:.2f}] ({20*u:.2f},{20*u:.2f});")
        b.append(f"\\draw[fleche] (0,0) -- ({20.8*u:.2f},0) node[below left, etiq] {{force}};")
        b.append(f"\\draw[fleche] (0,0) -- (0,{20.8*u:.2f}) node[above, etiq] {{courage}};")
        for v in (0, 10, 20):
            if v < 20:
                b.append(f"\\node[ind] at ({v*u:.2f},-0.25) {{{v}}};")
            b.append(f"\\node[ind, anchor=east] at (-0.05,{v*u:.2f}) {{{v}}};")
    if rayon:
        b.append(f"\\draw[gray, thick, dashed] ({marque[0]*u:.2f},{marque[1]*u:.2f}) circle ({rayon*u:.2f});")
    for nom, f, c, cl in PERSO:
        if cl == "C":
            b.append(f"\\node[draw=trait, fill=valcol, circle, inner sep=0pt, minimum size=2.6mm] at ({f*u:.2f},{c*u:.2f}) {{}};")
        else:
            b.append(f"\\node[draw=accent, fill=refcol, regular polygon, regular polygon sides=3, inner sep=0pt, minimum size=3.6mm] at ({f*u:.2f},{c*u:.2f}) {{}};")
    b.append(f"\\node[draw=trait, very thick, fill=white, star, star points=5, inner sep=0pt, minimum size=4.2mm] at ({marque[0]*u:.2f},{marque[1]*u:.2f}) {{}};")
    if titre:
        b.append(f"\\node[etiq] at ({10*u:.2f},{21.8*u:.2f}) {{{titre}}};")
    b.append("\\end{scope}")
    return "\n".join(b)


def legende(x, y):
    return (f"\\node[draw=trait, fill=valcol, circle, inner sep=0pt, minimum size=2.6mm] at ({x},{y}) {{}};"
            f"\\node[etiq, anchor=west] at ({x+0.2},{y}) {{Chevalier}};"
            f"\\node[draw=accent, fill=refcol, regular polygon, regular polygon sides=3, inner sep=0pt, minimum size=3.6mm] at ({x},{y-0.5}) {{}};"
            f"\\node[etiq, anchor=west] at ({x+0.2},{y-0.5}) {{Fantassin}};"
            f"\\node[draw=trait, very thick, fill=white, star, star points=5, inner sep=0pt, minimum size=4.2mm] at ({x},{y-1.0}) {{}};"
            f"\\node[etiq, anchor=west] at ({x+0.2},{y-1.0}) {{inconnu}};")


def knn_nuage():
    b = [nuage(u=0.36), legende(8.0, 6.5)]
    b.append("\\node[note, anchor=west, text width=5.5cm] at (7.8,4.0) {Nouveau personnage :\\\\force 10, courage 12.\\\\Quel est son type ?};")
    save("knn_nuage", "\n".join(b))


def knn_k1_k3():
    ds = sorted(dist((f, c), X) for _, f, c, _ in PERSO)
    r1 = (ds[0] + ds[1]) / 2
    r3 = (ds[2] + ds[3]) / 2
    b = [nuage(u=0.33, rayon=r1, titre="$k = 1$ : 1 fantassin"),
         nuage(u=0.33, x0=7.7, rayon=r3, titre="$k = 3$ : 2 chevaliers, 1 fantassin")]
    b.append("\\node[etiq, text=accent] at (3.3,-0.9) {prédiction : Fantassin};")
    b.append("\\node[etiq, text=trait] at (11.0,-0.9) {prédiction : Chevalier};")
    save("knn_k1_k3", "\n".join(b))


def knn_etapes():
    b = []
    txt = ["1. Calculer la\\\\distance de $x$ à\\\\chaque donnée",
           "2. Trier les données\\\\par distance\\\\croissante",
           "3. Garder les\\\\$k$ premières",
           "4. Compter les classes\\\\et renvoyer la\\\\classe majoritaire"]
    for i, t in enumerate(txt):
        b.append(f"\\node[boite, minimum width=30mm, minimum height=17mm] (e{i}) at ({i*3.75:.2f},0) {{{t}}};")
        if i:
            b.append(f"\\draw[fleche] (e{i-1}) -- (e{i});")
    save("knn_etapes", "\n".join(b))


def distance_euclidienne():
    b = ["\\draw[gray!40] (0,0) grid (6,4);",
         "\\coordinate (A) at (1,1); \\coordinate (B) at (5,3.5); \\coordinate (H) at (5,1);",
         "\\draw[trait, very thick] (A) -- (B) node[midway, above left, etiq] {$d(A, B)$};",
         "\\draw[accent, thick, dashed] (A) -- (H) node[midway, below, etiq, text=accent] {$x_B - x_A$};",
         "\\draw[accent, thick, dashed] (H) -- (B) node[midway, right, etiq, text=accent] {$y_B - y_A$};",
         "\\fill[trait] (A) circle (2.5pt) node[below left, etiq] {$A(x_A, y_A)$};",
         "\\fill[trait] (B) circle (2.5pt) node[above right, etiq] {$B(x_B, y_B)$};",
         "\\draw (H) ++(-0.25,0) -- ++(0,0.25) -- ++(0.25,0);",
         "\\node[note, anchor=west, text width=5.6cm] at (6.6,2) {Théorème de Pythagore :\\\\$d(A,B) = \\sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}$};"]
    save("distance_euclidienne", "\n".join(b))


if __name__ == "__main__":
    recherche_occurrence(); recherche_absente(); maximum_invariant()
    glouton_rendu_38(); glouton_monnaie_contre_exemple(); glouton_chemin(); glouton_carres(); sac_a_dos_glouton()
    tri_selection_etapes()
    zones("tri_selection_invariant", "zone triée et définitive", "zone non triée",
          "Ces éléments sont rangés et ne bougeront plus.",
          "Chacun de ces éléments est supérieur ou égal à tous ceux de la zone verte.")
    zones("tri_insertion_invariant", "zone triée (provisoire)", "pas encore examinée",
          "Ces éléments sont rangés entre eux, mais d'autres viendront peut-être s'intercaler.",
          "Ces éléments n'ont pas encore été regardés : ils peuvent être plus petits que ceux de la zone verte.")
    tri_insertion_une_etape(); tri_insertion_etapes(); insertion_pire_cas(); somme_escalier()
    dichotomie_trois_cas(); dicho_rows(23, "dichotomie_trouve", ""); dicho_rows(40, "dichotomie_absente", "on renvoie \\texttt{None}")
    dichotomie_variant()
    knn_nuage(); knn_k1_k3(); knn_etapes(); distance_euclidienne()


