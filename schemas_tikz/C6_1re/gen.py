# Génère les schémas TikZ du chapitre VI de Première
def doc(nom, corps):
    open(nom + ".tex", "w").write("\\documentclass[tikz, border=6pt]{standalone}\n\\input{pre.tex}\n\\begin{document}\\frenchspacing\n\\begin{tikzpicture}[font=\\sffamily]\n" + corps + "\n\\end{tikzpicture}\n\\end{document}\n")

BR = "decorate, decoration={brace, amplitude=4pt}, gray"
BM = "decorate, decoration={brace, amplitude=4pt, mirror}, gray"

def bande(morceaux, y=0, h=0.8, police="\\ttfamily"):
    """morceaux : (texte, largeur, couleur, étiquette, dessus ?)"""
    s, x = "", 0
    for t, l, c, e, haut in morceaux:
        s += f"\\draw[trait, thick, fill={c}] ({x},{y}) rectangle ({x+l:.2f},{y+h});\n\\node[font={police}\\small] at ({x+l/2:.2f},{y+h/2}) {{{t}}};\n"
        if e:
            if haut:
                s += f"\\draw[{BR}] ({x+.05:.2f},{y+h+.1}) -- ({x+l-.05:.2f},{y+h+.1});\n\\node[note, anchor=south, align=center] at ({x+l/2:.2f},{y+h+.28}) {{{e}}};\n"
            else:
                s += f"\\draw[{BM}] ({x+.05:.2f},{y-.1}) -- ({x+l-.05:.2f},{y-.1});\n\\node[note, anchor=north, align=center] at ({x+l/2:.2f},{y-.28}) {{{e}}};\n"
        x += l
    return s, x

# 1. élément HTML
s, L = bande([("<p class=\"consigne\">", 4.6, "valcol", "balise ouvrante", False),
              ("Remplir les champs", 4.2, "white", "contenu", False),
              ("</p>", 1.5, "valcol", "balise fermante", False)])
s += f"\\draw[{BR}] (1.0,.62) -- (4.25,.62);\n" .replace(".62", ".9")
s += "\\node[font=\\sffamily\\small, text=accent, anchor=south] at (2.6,1.08) {attribut \\texttt{class}, de valeur \\texttt{consigne}};\n"
s += f"\\draw[{BM}] (0,-1.0) -- ({L},-1.0);\n\\node[font=\\sffamily\\small\\bfseries, anchor=north] at ({L/2},-1.18) {{élément \\texttt{{p}} (un paragraphe)}};"
doc("element_html", s)

# 2. composants graphiques
s = r"""\draw[trait, thick, rounded corners=3pt] (0,0.2) rectangle (7.4,-6.0);
\fill[refcol] (0.03,0.17) rectangle (7.37,-0.35); \node[font=\sffamily\scriptsize] at (3.7,-0.09) {suggestion.html};
"""
def cot(y, t, x=5.9):
    return f"\\draw[accent, thick, {{Stealth[length=2.5mm]}}-] ({x},{y}) -- (7.9,{y});\n\\node[anchor=west, font=\\ttfamily\\small] at (7.95,{y}) {{{t}}};\n"
s += r"""\node[anchor=west, font=\sffamily\small] at (0.3,-1) {Titre du livre};
\draw[trait, fill=white] (3,-0.75) rectangle (5.8,-1.25);
\node[anchor=west, font=\sffamily\small] at (0.3,-1.9) {Genre};
\draw[trait, fill=white] (3,-1.65) rectangle (5.8,-2.15); \node[anchor=west, font=\sffamily\small] at (3.05,-1.9) {Roman};
\fill[trait] (5.35,-1.82) -- (5.65,-1.82) -- (5.5,-2.0) -- cycle;
\node[anchor=west, font=\sffamily\small] at (0.3,-2.8) {Format :};
\draw[trait] (3.1,-2.8) circle (0.12); \fill[trait] (3.1,-2.8) circle (0.06); \node[anchor=west, font=\sffamily\small] at (3.2,-2.8) {papier};
\draw[trait] (4.6,-2.8) circle (0.12); \node[anchor=west, font=\sffamily\small] at (4.7,-2.8) {numérique};
\draw[trait] (0.4,-3.58) rectangle (0.64,-3.82); \node[anchor=west, font=\sffamily\small] at (0.7,-3.7) {Me prévenir quand le livre arrive};
\draw[trait, fill=refcol, rounded corners=1pt] (0.4,-4.35) rectangle (1.9,-4.85); \node[font=\sffamily\small] at (1.15,-4.6) {Valider};
\node[anchor=west, font=\sffamily\small] at (0.3,-5.5) {Voir aussi \textcolor{blue!70!black}{\underline{la bibliothèque numérique Gallica}}};
"""
s += cot(-1, "<input type=\"text\">") + cot(-1.9, "<select>") + cot(-2.8, "<input type=\"radio\">", 6.6) + cot(-3.7, "<input type=\"checkbox\">", 6.0) + cot(-4.6, "<button>", 2.0) + cot(-5.5, "<a>", 6.5)
doc("composants_graphiques", s)

# 3. de l'événement à la page
s = r"""\tikzset{b/.style={draw=trait, thick, fill=valcol, rounded corners=2pt, minimum width=27mm, minimum height=13mm, align=center, font=\sffamily\small}}
\node[b, fill=white] (u) at (0,0) {utilisateur};
\node[b] (c) at (4.6,0) {composant\\\ttfamily <button>};
\node[b, fill=refcol] (f) at (9.6,0) {fonction\\\ttfamily ajouter()};
\node[b] (p) at (9.6,-2.6) {élément\\\ttfamily <span>};
\draw[fleche] (u) -- node[above, font=\sffamily\small]{action} (c);
\draw[fleche, accent] (c) -- node[above, font=\sffamily\small, align=center]{événement\\\ttfamily click} (f);
\draw[fleche] (f) -- node[right, font=\sffamily\small]{modifie} (p);
\draw[fleche] (p) -| node[pos=0.25, below, font=\sffamily\small]{la page affichée change} (u);
\node[note, anchor=south] at (4.6,0.85) {décrit en HTML};
\node[note, anchor=south] at (9.6,0.85) {écrite en JavaScript};"""
doc("evenement_fonction", s)

# 4. URL
s, L = bande([("http", 1.2, "valcol", "protocole", False), ("://", .8, "white", "", False), ("localhost", 2.2, "refcol", "machine\\\\(le serveur)", False),
              (":8000", 1.5, "white", "port", False), ("/recherche", 2.5, "valcol", "chemin de\\\\la ressource", False), ("?", .5, "white", "", False), ("auteur=Verne\\&genre=roman", 6.0, "refcol", "paramètres", False)])
doc("url_decoupee", s)

# 5. chronogrammes
def chrono(nom, H, items, xa=3.6, xb=9.2, g="Client\\\\(navigateur)", d="Serveur\\\\(médiathèque)"):
    s = f"\\node[font=\\sffamily\\bfseries\\small, align=center] at ({xa},0.6) {{{g}}};\n\\node[font=\\sffamily\\bfseries\\small, align=center] at ({xb},0.6) {{{d}}};\n"
    for x in (xa, xb):
        s += f"\\draw[trait, thick, -{{Stealth[length=3mm]}}] ({x},0.15) -- ({x},{-H});\n"
    for it in items:
        if it[0] in "><":
            _, y, t = it
            a, b, c = (xa, xb, "trait") if it[0] == ">" else (xb, xa, "vert")
            s += f"\\draw[{c}, thick, -{{Stealth[length=2.5mm]}}] ({a},{y}) -- ({b},{y-.12});\n\\node[font=\\sffamily\\small, text={c}, anchor=south, align=center, inner sep=2pt] at ({(xa+xb)/2},{y-.02}) {{{t}}};\n"
        else:
            _, y, t, c = it
            an, x = ("east", xa-.15) if it[0] == "A" else ("west", xb+.15)
            s += f"\\node[font=\\sffamily\\small, text={c}, anchor={an}, align={'right' if it[0]=='A' else 'left'}] at ({x},{y}) {{{t}}};\n"
    doc(nom, s)

chrono("echange_client_serveur", 7.0, [
 ("A", -.4, "\\textbf{1.} clic sur le lien", "trait"), (">", -.7, "\\textbf{2.} requête : GET /heure"),
 ("B", -1.6, "\\textbf{3.} exécute\\\\\\ttfamily page\\_heure()", "accent"), ("<", -2.2, "\\textbf{4.} réponse : 200 OK + HTML"),
 ("A", -3.1, "\\textbf{5.} lit le HTML\\\\et affiche la page", "trait"), (">", -3.7, "\\textbf{6.} requête : GET /style.css"),
 ("<", -4.6, "\\textbf{7.} réponse : 200 OK + CSS"), ("A", -5.5, "\\textbf{8.} met la page en forme", "trait"),
])
chrono("clic_sans_requete", 5.4, [
 (">", -.5, "requête : GET /script.js"), ("B", -1.0, "envoie le fichier,\\\\\\textbf{sans l'exécuter}", "trait"), ("<", -1.5, "réponse : le texte du script"),
 ("A", -2.3, "exécute le script", "accent"), ("A", -3.4, "clic sur le bouton", "trait"), ("A", -4.3, "exécute\\\\\\ttfamily afficherHeure()", "accent"),
 ("B", -3.85, "ne reçoit rien", "gray"),
])
chrono("cookie_visites", 6.6, [
 (">", -.5, "GET /visites"), ("B", -.9, "aucun cookie :\\\\1\\textsuperscript{re} visite", "trait"), ("<", -1.4, "Set-Cookie: visites=1"),
 ("A", -1.9, "enregistre\\\\\\ttfamily visites=1", "accent"),
 (">", -3.0, "GET /visites\\\\Cookie: visites=1"), ("B", -3.5, "calcule 1 + 1", "trait"), ("<", -4.0, "Set-Cookie: visites=2"),
 ("A", -4.5, "remplace par\\\\\\ttfamily visites=2", "accent"), (">", -5.7, "GET /visites\\\\Cookie: visites=2"),
])

# 6. anatomie requête / réponse
def message(y, lignes, titre, x0=0, l=8.2):
    s = f"\\node[font=\\sffamily\\bfseries\\small, anchor=west] at ({x0},{y+.35}) {{{titre}}};\n"
    for t, n, c, e in lignes:
        h = .5*n + .1
        s += f"\\draw[trait, thick, fill={c}] ({x0},{y}) rectangle ({x0+l},{y-h});\n\\node[anchor=west, font=\\ttfamily\\small, align=left] at ({x0+.1},{y-h/2}) {{{t}}};\n"
        s += f"\\node[note, anchor=west] at ({x0+l+.2},{y-h/2}) {{{e}}};\n"
        y -= h
    return s
def sens(y, a, b, texte, c, tete="-{Stealth[length=3mm]}"):
    return f"""\\node[poste, minimum width=20mm] (a) at (1,{y}) {{{a}}}; \\node[poste, minimum width=20mm] (b) at (7.2,{y}) {{{b}}};
\\draw[{c}, very thick, {tete}] (a) -- node[above, font=\\sffamily\\small] {{{texte}}} (b);
"""
s = sens(1.5, "client", "serveur", "requête", "trait")
s += message(0, [("GET /heure HTTP/1.1", 1, "refcol", "première ligne :\\\\ce que l'on demande"), ("Host: localhost:8000\\\\User-Agent: Mozilla/5.0 ...\\\\Accept: text/html", 3, "valcol", "en-têtes :\\\\des précisions")], "")
doc("requete_http", s)
s = sens(1.5, "client", "serveur", "réponse", "vert", "{Stealth[length=3mm]}-")
s += message(0, [("HTTP/1.1 200 OK", 1, "refcol", "première ligne :\\\\le résultat"), ("Content-Type: text/html; charset=utf-8\\\\Content-Length: 355", 2, "valcol", "en-têtes :\\\\des précisions"), ("", .5, "white", "ligne vide"), ("<!DOCTYPE html>\\\\<html lang=\"fr\"> ...", 2, "white", "corps :\\\\la page demandée")], "")
doc("reponse_http", s)

# 7. GET / POST
s = message(0, [("GET /recherche?\\textcolor{accent}{auteur=Verne\\&genre=roman} HTTP/1.1", 1, "refcol", "paramètres\\\\dans l'URL"), ("Host: localhost:8000", 1, "valcol", ""), ], "Formulaire de recherche : méthode GET", l=10.2)
s += message(-2.6, [("POST /connexion HTTP/1.1", 1, "refcol", "URL sans paramètre"), ("Host: localhost:8000\\\\Content-Length: 33", 2, "valcol", ""), ("", .5, "white", ""), ("\\textcolor{accent}{identifiant=camille\\&mdp=essai+974}", 1, "white", "paramètres\\\\dans le corps")], "Formulaire de connexion : méthode POST", l=10.2)
doc("get_post_parametres", s)

# 8. HTTP / HTTPS
def ligne(y, titre, vu, c, col):
    return f"""\\node[font=\\sffamily\\bfseries, anchor=west] at (0,{y+1.25}) {{{titre}}};
\\node[poste] (a) at (.8,{y}) {{client}}; \\node[serveur] (b) at (12.6,{y}) {{serveur}};
\\draw[lien, very thick] (a) -- (b);
\\node[draw={col}, thick, fill={c}, font=\\ttfamily\\small, align=left] (m) at (6.7,{y}) {{{vu}}};
"""
s = ligne(0, "Avec HTTP", "POST /connexion HTTP/1.1\\\\identifiant=camille\\&mdp=essai+974", "refcol", "accent")
s += r"\node[font=\sffamily\small, text=accent] at (6.7,-0.95) {un observateur du réseau lit tout, mot de passe compris};" + "\n"
s += ligne(-3, "Avec HTTPS", "8f 1c e4 07 b9 52 6d a0 3e 91 c7 ...", "valcol", "trait")
s += r"\node[font=\sffamily\small, text=vert] at (6.7,-3.75) {il lit le nom du serveur, mais pas le contenu des échanges};"
doc("http_https", s)
