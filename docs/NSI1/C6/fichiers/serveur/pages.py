"""Les calculs du serveur de la médiathèque.

Chaque fonction page_... fabrique le texte HTML d'une page, puis le renvoie.
C'est ensuite serveur.py qui l'envoie au navigateur.
"""
from datetime import datetime
from html import escape

LIVRES = [
    {"titre": "Vingt mille lieues sous les mers", "auteur": "Jules Verne", "genre": "roman"},
    {"titre": "Le Tour du monde en quatre-vingts jours", "auteur": "Jules Verne", "genre": "roman"},
    {"titre": "Paul et Virginie", "auteur": "Bernardin de Saint-Pierre", "genre": "roman"},
    {"titre": "Les Fleurs du mal", "auteur": "Charles Baudelaire", "genre": "poesie"},
    {"titre": "Poèmes barbares", "auteur": "Leconte de Lisle", "genre": "poesie"},
    {"titre": "Le Cid", "auteur": "Pierre Corneille", "genre": "theatre"},
    {"titre": "L'Avare", "auteur": "Molière", "genre": "theatre"},
]


def habiller(titre, contenu):
    """titre : le titre de la page ; contenu : le HTML propre à cette page.
    Renvoie la page HTML complète."""
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>{titre}</title>
    <link rel="icon" href="data:,">
    <link rel="stylesheet" href="/style.css">
</head>
<body>
    <h1>{titre}</h1>
    {contenu}
    <p><a href="/">Retour à l'accueil</a></p>
</body>
</html>
"""


def lire_heure():
    """Renvoie l'heure de la machine du serveur, par exemple "10:30:00"."""
    return datetime.now().strftime("%H:%M:%S")


def page_heure():
    """Renvoie le code HTML d'une page qui contient l'heure du serveur."""
    heure = lire_heure()
    contenu = "<p>Le serveur a fabriqué cette page à " + heure + ".</p>"
    return habiller("L'heure du serveur", contenu)


def page_recherche(parametres):
    """parametres : dictionnaire des paramètres reçus, avec les clés "auteur" et "genre".
    Renvoie une page avec les livres du genre demandé dont l'auteur contient le texte saisi."""
    auteur = parametres.get("auteur", "")
    genre = parametres.get("genre", "")
    lignes = ""
    nombre = 0
    for livre in LIVRES:
        if auteur.lower() in livre["auteur"].lower() and livre["genre"] == genre:
            lignes = lignes + f"<li>{livre['titre']} ({livre['auteur']})</li>"
            nombre = nombre + 1
    # escape : le texte saisi est affiché comme du texte, jamais comme du code HTML
    contenu = f"<p>Auteur : « {escape(auteur)} », genre : « {escape(genre)} »</p>"
    contenu = contenu + f"<p>Nombre de livres trouvés : {nombre}</p><ul>{lignes}</ul>"
    return habiller("Résultat de la recherche", contenu)


def page_connexion(parametres):
    """parametres : dictionnaire des paramètres reçus, avec les clés "identifiant" et "mdp".
    Renvoie une page d'accueil personnalisée (aucune vérification : c'est une maquette)."""
    identifiant = parametres.get("identifiant", "")
    return habiller("Connexion", f"<p>Bonjour {escape(identifiant)} !</p>")


def page_visites(nombre):
    """nombre : le nombre de visites, celle-ci comprise.
    Renvoie une page qui affiche ce nombre."""
    return habiller("Vos visites", f"<p>Vous avez ouvert cette page {nombre} fois.</p>")


def page_erreur():
    """Renvoie la page affichée quand la ressource demandée n'existe pas."""
    return habiller("Erreur 404", "<p>Cette page n'existe pas sur ce serveur.</p>")
