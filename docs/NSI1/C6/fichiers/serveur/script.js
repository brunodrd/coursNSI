function afficherHeure() {
    let zone = document.getElementById("heure");
    zone.textContent = new Date().toLocaleTimeString("fr-FR");
}

let bouton = document.getElementById("bouton");
bouton.addEventListener("click", afficherHeure);
