// Paramètres : jours, le nombre de jours de retard, et livres, le nombre de livres.
// Renvoie la pénalité en centimes.
function penalite(jours, livres) {
    return 0;   // à modifier
}

// Lit les deux champs, calcule la pénalité et l'affiche dans la page.
function calculer() {
    let jours = Number(document.getElementById("jours").value);
    let livres = Number(document.getElementById("livres").value);
    let centimes = penalite(jours, livres);
    let resultat = document.getElementById("resultat");
    resultat.textContent = "À payer : " + (centimes / 100).toFixed(2) + " €";
}
