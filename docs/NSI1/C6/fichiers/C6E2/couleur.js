function afficherCouleur() {
    let r = document.getElementById("rouge").value;
    let v = document.getElementById("vert").value;
    let b = document.getElementById("bleu").value;
    let apercu = document.getElementById("apercu");
    apercu.style.backgroundColor = "rgb(" + r + ", " + v + ", " + b + ")";
}
