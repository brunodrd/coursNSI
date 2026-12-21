-- examen.lua : filtre pandoc « sujet d'examen » pour la chaîne MkDocs → PDF
-- À utiliser APRÈS le lecteur mkdocs.lua, via le fichier de réglages examen.yaml :
--
--   pandoc -d examen sujet.md -o sujet.pdf                  (sujet élève)
--   CORRECTIONS=oui pandoc -d examen sujet.md -o corrige.pdf (corrigé)
--
-- Ce que fait le filtre :
--   1. page de garde générée à partir de l'en-tête YAML du sujet ;
--   2. en pied de chaque page, comme sur les sujets officiels : code du
--      sujet à gauche, « Page : x / N » à droite ;
--   3. chaque « Exercice n (p points) » commence sur une nouvelle page,
--      les figures sont numérotées à partir de 1 dans chaque exercice ;
--   4. les questions (listes numérotées 1. 2. 3. au premier niveau d'un
--      exercice) sont numérotées en continu dans tout l'exercice, quelles
--      que soient les parties et le texte intercalé ;
--   5. mise en page sobre pour la photocopie : encadrés en gris, liens noirs ;
--   6. contrôles qui ARRÊTENT la compilation :
--        - nombre d'exercices différent de « nb-exercices » (3 par défaut,
--          note de service du 11/09/2026) ;
--        - somme des points des exercices + « langue » différente de « total » ;
--        - lecteur autre que mkdocs.lua à jour (sujet ou corrigé indécidable) ;
--        - « legendes: true » absent (les figures perdraient leur numéro).
--      et un simple avertissement si un exercice ne commence pas par
--      « Cet exercice porte sur » (phrase mise en italique, comme sur les
--      sujets officiels ; inutile de l'écrire entre * dans le source).
--
-- En-tête YAML attendu (voir gabarit_sujet.md) :
--   entete, epreuve, session, matiere, date-epreuve, duree, code-sujet,
--   calculatrice (true/false), langue (points), langue-criteres (true/false),
--   total (20 par défaut), nb-exercices (3 par défaut),
--   legendes: true (« corrections: false » est désormais facultatif : le
--   sujet est la version par défaut, le corrigé demande CORRECTIONS=oui)
-- Un champ de la page de garde laissé vide ("") supprime sa ligne ;
-- absent, il prend sa valeur par défaut (celle d'un sujet de bac).
-- Gabarits : gabarit_sujet.md (bac blanc), gabarit_devoir.md (devoir type bac).
-- Les métadonnées passées par -M arrivent jusqu'à ce filtre (contrairement
-- au lecteur) : pandoc -d examen -M code-sujet=BB-NSI-2 sujet.md -o …
-- Métadonnées du PDF : le titre est celui de la page de garde (« epreuve »,
-- à défaut « matiere »), le sujet est « matiere » ; « titre-pdf » et
-- « sujet-pdf » dans l'en-tête YAML l'emportent. L'auteur vient de mkdocs.lua.

------------------------------------------------------------------------
-- Outils
------------------------------------------------------------------------

local function stop(msg)
  error("\n\nexamen.lua : " .. msg .. "\n", 0)
end

local function avertir(msg)
  io.stderr:write("examen.lua : attention, " .. msg .. "\n")
end

local function vaut_non(s)
  s = tostring(s):lower()
  return s == "false" or s == "non" or s == "no" or s == "0"
end

local function vrai(v, defaut)
  if v == nil then return defaut end
  if v == true or v == false then return v end
  return not vaut_non(pandoc.utils.stringify(v))
end

local function texte(v)
  if v == nil then return nil end
  return pandoc.utils.stringify(v)
end

local function nombre(v, defaut)
  if v == nil then return defaut end
  local s = pandoc.utils.stringify(v):gsub(",", ".")
  local n = tonumber(s)
  if not n then stop("valeur numérique attendue, reçu « " .. s .. " »") end
  return n
end

-- 6 -> "6", 6.5 -> "6,5"
local function affiche(n)
  if n == math.floor(n) then return string.format("%d", n) end
  return (string.format("%g", n):gsub("%.", ","))
end

-- Valeur YAML -> LaTeX (accents, &, %, _ … correctement échappés)
local function tex(v)
  if v == nil then return "" end
  local inl
  if pandoc.utils.type(v) == "Inlines" then
    inl = v
  else
    inl = pandoc.Inlines(pandoc.utils.stringify(v))
  end
  return (pandoc.write(pandoc.Pandoc({ pandoc.Plain(inl) }), "latex"):gsub("%s+$", ""))
end

local EN_LETTRES = { "un", "deux", "trois", "quatre", "cinq", "six" }

------------------------------------------------------------------------
-- Corrections : sujet ou corrigé ?
------------------------------------------------------------------------

-- Le lecteur mkdocs.lua a déjà retiré (ou non) les encadrés success, et
-- transmet sa décision dans la métadonnée corrections-imprimees : on la
-- reprend telle quelle (page de garde « CORRIGÉ » si et seulement si les
-- corrections sont dans le PDF). Sujet par défaut ; corrigé avec
-- CORRECTIONS=oui.
local function mode_corrige(meta)
  local v = meta["corrections-imprimees"]
  if v == true then return true end
  if v == false then return false end
  stop("le lecteur n'a pas dit si les corrections sont imprimées.\n"
    .. "  Le sujet doit être lu par mkdocs.lua à jour (pandoc -d examen …).")
end

------------------------------------------------------------------------
-- Préambule LaTeX du mode examen
------------------------------------------------------------------------

local GRIS = [[
\definecolor{admBleu}{gray}{0.35}\definecolor{admCyan}{gray}{0.35}
\definecolor{admTurquoise}{gray}{0.35}\definecolor{admVert}{gray}{0.35}
\definecolor{admVertClair}{gray}{0.35}\definecolor{admOrange}{gray}{0.35}
\definecolor{admRouge}{gray}{0.35}\definecolor{admViolet}{gray}{0.35}
\definecolor{admGris}{gray}{0.35}
]]

local function preambule(code, corrige, couleurs)
  local gauche = code
  if corrige then gauche = gauche .. " \\textemdash{} \\textbf{Corrigé}" end
  return [[
\usepackage{fancyhdr,lastpage}
\usepackage[labelsep=period,font=small]{caption}
\pagestyle{fancy}\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}
\fancyfoot[L]{\small ]] .. gauche .. [[}
\fancyfoot[R]{\small Page : \thepage{} / \pageref*{LastPage}}
\renewcommand{\labelenumi}{\textbf{\arabic{enumi}.}}
]] .. (couleurs and "" or GRIS)
end

------------------------------------------------------------------------
-- Page de garde
------------------------------------------------------------------------

local function page_de_garde(meta, nb_ex, langue, total, corrige)
  local L = {}
  local function add(s) L[#L + 1] = s end
  -- valeur du champ, sa valeur par défaut s'il est absent,
  -- nil s'il est vide ("") : la ligne est alors omise
  local function champ(cle, defaut)
    local v = meta[cle]
    if v == nil then return defaut end
    if pandoc.utils.stringify(v) == "" then return nil end
    return v
  end
  local entete = champ("entete", "Baccalauréat général")
  local epreuve = champ("epreuve", "Épreuve d’enseignement de spécialité")
  local session = champ("session", nil)
  local matiere = champ("matiere", "Numérique et sciences informatiques")
  add("\\thispagestyle{fancy}")
  add("\\begin{center}")
  add("\\vspace*{1.5cm}")
  if entete then
    add("{\\large\\bfseries\\MakeUppercase{" .. tex(entete) .. "}\\par}\\medskip")
  end
  if epreuve then
    add("{\\large\\bfseries\\MakeUppercase{" .. tex(epreuve) .. "}\\par}\\medskip")
  end
  if session then
    add("{\\large\\bfseries SESSION " .. tex(session) .. "\\par}")
  end
  add("\\vspace{1.5cm}")
  if matiere then
    add("{\\Large\\bfseries\\MakeUppercase{" .. tex(matiere) .. "}\\par}")
  end
  add("\\vspace{1cm}")
  if champ("date-epreuve", nil) then
    add("{\\large\\bfseries\\MakeUppercase{Épreuve du " .. tex(meta["date-epreuve"]) .. "}\\par}")
    add("\\vspace{1cm}")
  end
  if corrige then
    add("\\fbox{\\parbox{8cm}{\\centering\\vspace{2mm}{\\LARGE\\bfseries CORRIGÉ}\\\\[1mm]"
      .. "ne pas distribuer aux candidats\\vspace{2mm}}}\\par\\vspace{1cm}")
  end
  add("{\\large Durée de l’épreuve : " .. tex(meta.duree or "3 heures 30") .. "\\par}\\medskip")
  if vrai(meta.calculatrice, false) then
    add("{\\large L’usage de la calculatrice est autorisé.\\par}")
  else
    add("{\\large L’usage de la calculatrice n’est pas autorisé.\\par}")
  end
  add("\\vspace{1.5cm}")
  add("Dès que ce sujet vous est remis, assurez-vous qu’il est complet.\\par\\smallskip")
  add("Ce sujet comporte \\pageref*{LastPage} pages numérotées de "
    .. "1/\\pageref*{LastPage} à \\pageref*{LastPage}/\\pageref*{LastPage}.\\par")
  add("\\vspace{1cm}")
  local mot = EN_LETTRES[nb_ex] or tostring(nb_ex)
  if nb_ex == 1 then
    add("Le sujet est composé d’un seul exercice.\\par")
  else
    add("Le sujet est composé de " .. mot .. " exercices indépendants.\\par\\smallskip")
    add("Le candidat traite les " .. mot .. " exercices.\\par")
  end
  if langue > 0 then
    add("\\vspace{1cm}")
    add("La maîtrise de la langue est prise en compte à hauteur de "
      .. affiche(langue) .. " point" .. (langue > 1 and "s" or "")
      .. " sur " .. affiche(total) .. ".\\par")
    if vrai(meta["langue-criteres"], false) then
      add("{\\small (orthographe, syntaxe, formulation du raisonnement, "
        .. "vocabulaire juste et adapté)\\par}")
    end
  end
  add("\\end{center}")
  add("\\newpage")
  return pandoc.RawBlock("latex", table.concat(L, "\n"))
end

------------------------------------------------------------------------
-- Exercices, questions, figures
------------------------------------------------------------------------

local MOTIF_EXERCICE = "^Exercice%s+(%d+)%s*%(%s*([%d%.,]+)%s*points?%s*%)"

local function est_debut_encadre(b)
  return b.t == "RawBlock" and b.format == "latex" and b.text:match("^\\begin{mkd") ~= nil
end
local function est_fin_encadre(b)
  return b.t == "RawBlock" and b.format == "latex" and b.text:match("^\\end{mkd") ~= nil
end

local function est_question(b)
  if b.t ~= "OrderedList" then return false end
  local st = b.listAttributes.style
  return st == "Decimal" or st == "DefaultStyle"
end

local function traite_corps(blocs, nouvelle_page)
  local sortie = {}
  local exercices = {}        -- { {num=, points=} }
  local q = 0                 -- dernier numéro de question de l'exercice courant
  local dans_exercice = false
  local profondeur = 0        -- encadrés ouverts (corrections, onglets…)
  local attend_intro = nil    -- n° d'exercice dont on vérifie l'introduction

  for _, b in ipairs(blocs) do
    if attend_intro and b.t ~= "Header" then
      local s = pandoc.utils.stringify(b)
      if not s:match("^Cet exercice porte sur") then
        avertir("l'exercice " .. attend_intro
          .. " ne commence pas par « Cet exercice porte sur … ».")
      elseif b.t == "Para" and not (#b.content == 1 and b.content[1].t == "Emph") then
        -- en italique, comme sur les sujets officiels
        b = pandoc.Para({ pandoc.Emph(b.content) })
      end
      attend_intro = nil
    end

    if b.t == "Header" then
      local titre = pandoc.utils.stringify(b.content)
      local num, pts = titre:match(MOTIF_EXERCICE)
      if num then
        exercices[#exercices + 1] = { num = tonumber(num),
          points = tonumber((pts:gsub(",", "."))) }
        if nouvelle_page and #exercices > 1 then
          sortie[#sortie + 1] = pandoc.RawBlock("latex", "\\newpage")
        end
        sortie[#sortie + 1] = pandoc.RawBlock("latex", "\\setcounter{figure}{0}")
        q, dans_exercice, attend_intro = 0, true, tonumber(num)
      elseif titre:match("^Annexe") then
        sortie[#sortie + 1] = pandoc.RawBlock("latex", "\\newpage")
        dans_exercice = false
      elseif titre:match("^Exercice") then
        stop("titre d'exercice mal formé : « " .. titre .. " ».\n"
          .. "  Forme attendue : « Exercice 1 (6 points) ».")
      end
      sortie[#sortie + 1] = b
    elseif est_debut_encadre(b) then
      profondeur = profondeur + 1
      sortie[#sortie + 1] = b
    elseif est_fin_encadre(b) then
      profondeur = profondeur - 1
      sortie[#sortie + 1] = b
    elseif dans_exercice and profondeur == 0 and est_question(b) then
      b.listAttributes = pandoc.ListAttributes(q + 1, "DefaultStyle", "DefaultDelim")
      q = q + #b.content
      sortie[#sortie + 1] = b
    else
      sortie[#sortie + 1] = b
    end
  end
  return sortie, exercices
end

------------------------------------------------------------------------
-- Point d'entrée
------------------------------------------------------------------------

function Pandoc(doc)
  local meta = doc.meta

  -- figures numérotées : le lecteur doit garder les légendes
  if not vrai(meta.legendes, false) then
    stop("ajoutez « legendes: true » dans l'en-tête YAML du sujet\n"
      .. "  (sinon les figures perdent leur légende « Figure n. … »).")
  end

  local corrige = mode_corrige(meta)
  local nouvelle_page = vrai(meta["nouvelle-page-exercice"], true)
  local blocs, exercices = traite_corps(doc.blocks, nouvelle_page)

  -- contrôle du nombre d'exercices
  local attendu = nombre(meta["nb-exercices"], 3)
  if #exercices ~= attendu then
    stop(string.format("%d exercice(s) trouvé(s), %d attendu(s).\n"
      .. "  Chaque exercice doit avoir un titre de la forme « Exercice 1 (6 points) ».",
      #exercices, attendu))
  end
  for i, ex in ipairs(exercices) do
    if ex.num ~= i then
      avertir(string.format("l'exercice n° %d est en position %d.", ex.num, i))
    end
  end

  -- contrôle du barème
  local langue = nombre(meta.langue, 0)
  local total = nombre(meta.total, 20)
  local somme = 0
  local detail = {}
  for _, ex in ipairs(exercices) do
    somme = somme + ex.points
    detail[#detail + 1] = affiche(ex.points)
  end
  if math.abs(somme + langue - total) > 1e-9 then
    stop(string.format("barème incohérent : exercices %s = %s, + langue %s = %s, "
      .. "au lieu de %s.", table.concat(detail, " + "), affiche(somme),
      affiche(langue), affiche(somme + langue), affiche(total)))
  end

  local code = meta["code-sujet"]
  if code == nil then avertir("pas de « code-sujet » dans l'en-tête YAML.") end

  -- métadonnées du PDF : le titre vient de la page de garde, et non du
  -- premier titre du sujet (« Exercice 1 … »), sauf si « titre-pdf » est donné
  if meta["titre-pdf"] == nil then
    local titre = texte(meta.epreuve)
    if not titre or titre == "" then titre = texte(meta.matiere) end
    if titre and titre ~= "" then meta["title-meta"] = pandoc.MetaString(titre) end
  end
  if meta["sujet-pdf"] == nil and texte(meta.matiere) and texte(meta.matiere) ~= "" then
    meta.subject = pandoc.MetaString(texte(meta.matiere))
  end

  -- mise en page
  meta.colorlinks = vrai(meta.couleurs, false)
  local hi = meta["header-includes"] or pandoc.MetaList({})
  if pandoc.utils.type(hi) ~= "List" then hi = pandoc.MetaList({ hi }) end
  hi:insert(pandoc.MetaBlocks({ pandoc.RawBlock("latex",
    preambule(tex(code), corrige, vrai(meta.couleurs, false))) }))
  meta["header-includes"] = hi

  table.insert(blocs, 1, page_de_garde(meta, #exercices, langue, total, corrige))
  io.stderr:write(string.format("examen.lua : %s, %d exercices (%s) + langue %s = %s points\n",
    corrige and "CORRIGÉ" or "sujet", #exercices, table.concat(detail, " + "),
    affiche(langue), affiche(total)))
  return pandoc.Pandoc(blocs, meta)
end
