
# Catalogue des annales NSI

Ce catalogue regroupe **281 exercices** issus des épreuves écrites du
baccalauréat NSI, de **2021 à 2026**.

Les exercices sont classés selon les thèmes du référentiel NSI.
Un thème peut être **dominant** ou **associé**.

<div id="catalogue-nsi">

  <div class="filtres-nsi">

    <label>Année
      <select id="annee-nsi">
        <option value="">Toutes les années</option>
      </select>
    </label>

    <div class="choix-themes-nsi">
      <span>Thèmes</span>
      <details id="panneau-themes-nsi">
        <summary>Sélectionner les thèmes</summary>
        <div id="theme-nsi" class="liste-themes-nsi"></div>
      </details>
    </div>

    <label>Combinaison
      <select id="mode-nsi">
        <option value="ET">Tous les thèmes (ET)</option>
        <option value="OU">Au moins un thème (OU)</option>
      </select>
    </label>

    <label>Statut
      <select id="statut-nsi">
        <option value="">Tous</option>
        <option value="dominant">Dominant</option>
        <option value="associe">Associé</option>
      </select>
    </label>

  </div>

  <p id="compteur-nsi">Chargement du catalogue…</p>

  <div id="resultats-nsi"></div>

</div>
