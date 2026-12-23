let compteur = 0;

function ajouter() {
    compteur = compteur + 1;
    let zone = document.getElementById("nombre");
    zone.textContent = compteur;
}

let bouton = document.getElementById("entree");
bouton.addEventListener("click", ajouter);
