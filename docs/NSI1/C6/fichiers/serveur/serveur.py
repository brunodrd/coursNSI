"""Serveur web de la médiathèque (chapitre VI de Première NSI).

Lancer : python3 serveur.py       Arrêter : Ctrl + C
Puis ouvrir http://localhost:8000 dans le navigateur.

La technique de ce fichier n'est pas au programme : lire plutôt pages.py.
Pour rendre le serveur accessible depuis les autres postes de la salle,
remplacer "127.0.0.1" par "0.0.0.0" dans ADRESSE (démonstration du professeur).
"""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock
from urllib.parse import parse_qsl, urlsplit

import pages

ADRESSE = "127.0.0.1"
PORT = 8000

# Fichiers envoyés tels quels, sans calcul : ressource -> (fichier, type)
FICHIERS = {
    "/": ("accueil.html", "text/html; charset=utf-8"),
    "/style.css": ("style.css", "text/css; charset=utf-8"),
    "/script.js": ("script.js", "text/javascript; charset=utf-8"),
    "/logo.svg": ("logo.svg", "image/svg+xml"),
}
DOSSIER = Path(__file__).parent
HTML = "text/html; charset=utf-8"
verrou = Lock()


class Mediatheque(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server_version = "ServeurNSI/1.0"
    sys_version = ""

    def do_GET(self):
        self.traiter("")

    def do_POST(self):
        taille = int(self.headers.get("Content-Length", 0))
        self.traiter(self.rfile.read(taille).decode("utf-8"))

    def traiter(self, corps):
        url = urlsplit(self.path)
        code, type_contenu, cookie = 200, HTML, None
        if self.command == "GET" and url.path in FICHIERS:
            nom, type_contenu = FICHIERS[url.path]
            contenu = (DOSSIER / nom).read_bytes()
        elif self.command == "GET" and url.path == "/heure":
            contenu = pages.page_heure()
        elif self.command == "GET" and url.path == "/recherche":
            contenu = pages.page_recherche(dict(parse_qsl(url.query)))
        elif url.path == "/connexion":
            donnees = corps if self.command == "POST" else url.query
            contenu = pages.page_connexion(dict(parse_qsl(donnees)))
        elif self.command == "GET" and url.path == "/visites":
            nombre = self.lire_visites() + 1
            cookie = f"visites={nombre}"
            contenu = pages.page_visites(nombre)
        else:
            code, contenu = 404, pages.page_erreur()
        if isinstance(contenu, str):
            contenu = contenu.encode("utf-8")
        self.journal(corps, code, type_contenu, cookie)
        self.send_response(code)
        self.send_header("Content-Type", type_contenu)
        self.send_header("Content-Length", str(len(contenu)))
        self.send_header("Cache-Control", "no-store")
        if cookie:
            self.send_header("Set-Cookie", cookie)
        self.end_headers()
        self.wfile.write(contenu)

    def lire_visites(self):
        for morceau in self.headers.get("Cookie", "").split(";"):
            nom, _, valeur = morceau.strip().partition("=")
            if nom == "visites" and valeur.isdecimal():
                return int(valeur)
        return 0

    def journal(self, corps, code, type_contenu, cookie):
        message = {200: "OK", 404: "Not Found"}[code]
        with verrou:
            print("REQUÊTE ", self.requestline)
            if "Cookie" in self.headers:
                print("         Cookie:", self.headers["Cookie"])
            if corps:
                print("         corps :", corps)
            print("RÉPONSE ", code, message, "|", type_contenu.split(";")[0])
            if cookie:
                print("         Set-Cookie:", cookie)
            print(flush=True)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print(f"Serveur prêt : http://localhost:{PORT}   (Ctrl + C pour l'arrêter)\n", flush=True)
    try:
        ThreadingHTTPServer((ADRESSE, PORT), Mediatheque).serve_forever()
    except KeyboardInterrupt:
        print("\nServeur arrêté.")
