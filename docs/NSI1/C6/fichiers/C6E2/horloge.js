let cadre = document.getElementById("cadre");
let aide = document.getElementById("aide");
let heure = document.getElementById("heure");

function afficherHeure() {
    heure.textContent = new Date().toLocaleTimeString("fr-FR");
}

function montrerAide() {
    aide.style.visibility = "visible";
}

function cacherAide() {
    aide.style.visibility = "hidden";
}

afficherHeure();
cadre.addEventListener("click", afficherHeure);
cadre.addEventListener("mouseover", montrerAide);
cadre.addEventListener("mouseout", cacherAide);
