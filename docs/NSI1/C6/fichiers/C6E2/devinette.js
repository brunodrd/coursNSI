let visible = false;

function basculer() {
    let solution = document.getElementById("solution");
    let bouton = document.getElementById("bouton");
    if (visible) {
        solution.style.visibility = "hidden";
        bouton.textContent = "Afficher la solution";
        visible = false;
    } else {
        solution.style.visibility = "visible";
        bouton.textContent = "Cacher la solution";
        visible = true;
    }
}
