-- mkdocs.lua : lecteur pandoc pour le Markdown de MkDocs Material
-- Usage : pandoc -f mkdocs.lua cours.md -o cours.pdf --pdf-engine=lualatex
--
-- Aucune modification du fichier source n'est nécessaire : emoji (police de
-- repli Noto Color Emoji), langue française et marges de 2 cm sont réglés ici.
--
-- Convertit :
--   !!! type "Titre"   /  ??? type "Titre"  /  ???+ type "Titre"  -> encadré coloré (tcolorbox)
--   === "Onglet"                                              -> encadré gris titré
--   ^^texte^^  (extension pymdownx.caret)                    -> texte souligné
--   « texte »                                                 -> espaces insécables
-- Les tableaux placés dans un encadré sont rendus en tabular
-- (longtable ne fonctionne pas à l'intérieur d'une tcolorbox).
-- Les encadrés et onglets indentés sous un élément de liste (numérotée ou à
-- puces) sont reconnus : le contenu des éléments de liste est aligné sur
-- 4 espaces, comme l'exige MkDocs (voir « Listes » plus bas).
--
-- Version élève par défaut : les encadrés success (corrections, section 2
-- de la charte) sont retirés du PDF ; le site n'est pas concerné.
-- Le corrigé ne s'obtient que sur demande explicite :
--   - pour un seul tirage, sans toucher au fichier :
--       CORRECTIONS=oui pandoc -d cours fiche.md -o fiche_corrige.pdf
--   - pour un document qui s'imprime toujours avec ses corrections :
--       « corrections: true » dans son en-tête YAML.
-- La variable l'emporte : CORRECTIONS=non donne toujours la version élève.
-- Une valeur non reconnue (CORRECTIONS=ouii) donne la version élève.
-- (pandoc -M corrections=false ne marche pas : les métadonnées de -M
-- n'arrivent pas jusqu'au lecteur.)
--
-- Métadonnées du PDF (Titre, Auteur, Sujet, Mots-clés, visibles avec
-- exiftool ou pdfinfo) : remplies sans « title: », qui imprimerait un grand
-- titre en tête de page. Titre = premier titre « # » du document, sans son
-- emoji ; auteur et sujet = METADONNEES_PDF ci-dessous. Un document peut les
-- fixer dans son en-tête YAML : titre-pdf, auteur-pdf, sujet-pdf, mots-cles-pdf.

------------------------------------------------------------------------
-- RÉGLAGES DE MISE EN PAGE PAR DÉFAUT
-- Ils s'appliquent à tous les cours. Un cours peut en changer un dans son
-- propre en-tête YAML (par exemple « geometry: margin=1.5cm ») : son
-- réglage l'emporte alors sur celui-ci.
------------------------------------------------------------------------
MISE_EN_PAGE = {
  lang       = "fr",
  geometry   = "margin=2cm",
  fontsize   = "11pt",
  colorlinks = true,          -- liens cliquables en couleur
  linkcolor  = "teal",
  urlcolor   = "teal",
  papersize  = "a4",
  -- linestretch = "1.1",
}

-- Métadonnées du PDF par défaut (voir section 6)
METADONNEES_PDF = {
  auteur = "Bruno DARID",
  sujet  = "Numérique et sciences informatiques",
}

local couleurs = {
  note = "admBleu", abstract = "admCyan", info = "admCyan", todo = "admCyan",
  tip = "admTurquoise", hint = "admTurquoise", success = "admVert",
  question = "admVertClair", warning = "admOrange", failure = "admRouge",
  danger = "admRouge", bug = "admRouge", example = "admViolet", quote = "admGris",
}

local titres_defaut = {
  note = "Note", abstract = "Résumé", info = "Info", todo = "À faire",
  tip = "Astuce", hint = "Astuce", success = "Succès", question = "Question",
  warning = "Attention", failure = "Échec", danger = "Danger", bug = "Bogue",
  example = "Exemple", quote = "Citation",
}

local PREAMBULE = [[
\directlua{
  luaotfload.add_fallback("repli", {
    "Noto Color Emoji:mode=harf;", "DejaVu Sans:mode=harf;" })
  luaotfload.add_fallback("replimono", {
    "Noto Color Emoji:mode=harf;", "DejaVu Sans Mono:mode=harf;" })
}
\setmainfont{Latin Modern Roman}[RawFeature={fallback=repli}]
\setsansfont{Latin Modern Sans}[RawFeature={fallback=repli}]
\setmonofont{Latin Modern Mono}[RawFeature={fallback=replimono}]
\clubpenalty=10000 \widowpenalty=10000  % pas de ligne isolée en haut ou en bas de page
\usepackage[most]{tcolorbox}
\usepackage{booktabs,array,calc}
\definecolor{admBleu}{HTML}{448AFF}
\definecolor{admCyan}{HTML}{00B8D4}
\definecolor{admTurquoise}{HTML}{00BFA5}
\definecolor{admVert}{HTML}{00C853}
\definecolor{admVertClair}{HTML}{64DD17}
\definecolor{admOrange}{HTML}{FF9100}
\definecolor{admRouge}{HTML}{FF1744}
\definecolor{admViolet}{HTML}{7C4DFF}
\definecolor{admGris}{HTML}{9E9E9E}
\tcbset{mkdadmstyle/.style 2 args={enhanced, arc=2pt, boxrule=0.4pt,
  leftrule=3pt, colframe=#1, colback=#1!5, colbacktitle=#1!15,
  coltitle=#1!45!black, fonttitle=\bfseries, title={#2},
  before skip=8pt, after skip=8pt}}
\newtcolorbox{mkdadm}[2]{breakable, mkdadmstyle={#1}{#2}}
\newtcolorbox{mkdadmfixe}[2]{mkdadmstyle={#1}{#2}}  % encadré court : insécable
\newtcolorbox{mkdtab}[2]{breakable, enhanced, arc=2pt, boxrule=0.4pt,
  colframe=black!25, colback=white, colbacktitle=black!6,
  coltitle=black!70, fonttitle=\small\bfseries, title={#2},
  before skip=6pt, after skip=6pt}
\newtcbox{\touche}{on line, boxrule=0.4pt, arc=1.5pt, colback=black!4,
  colframe=black!45, boxsep=0pt, left=2.5pt, right=2.5pt, top=1pt,
  bottom=1pt, fontupper=\footnotesize\sffamily}
]]

------------------------------------------------------------------------
-- Touches du clavier : ++ctrl+alt+del++  (extension pymdownx.keys)
------------------------------------------------------------------------

-- Noms affichés : les mêmes que sur le site MkDocs.
local noms_touches = {
  ctrl = "Ctrl", control = "Ctrl", alt = "Alt", shift = "Shift",
  cmd = "Cmd", command = "Cmd", meta = "Meta", windows = "Win", super = "Super",
  enter = "Enter", ["return"] = "Return", tab = "Tab", esc = "Esc", escape = "Esc",
  space = "Space", backspace = "Backspace", del = "Del", delete = "Del",
  insert = "Ins", home = "Home", ["end"] = "End",
  ["page-up"] = "Page Up", ["page-down"] = "Page Down",
  ["arrow-up"] = "↑", ["arrow-down"] = "↓", ["arrow-left"] = "←", ["arrow-right"] = "→",
  up = "↑", down = "↓", left = "←", right = "→",
}

local function nom_touche(k)
  local n = noms_touches[k:lower()]
  if n then return n end
  if #k == 1 then return k:upper() end            -- z -> Z
  if k:match("^[fF]%d+$") then return k:upper() end -- f5 -> F5
  return k:sub(1, 1):upper() .. k:sub(2)
end

local function combinaison(texte)
  local parts = {}
  for k in texte:gmatch("[^+]+") do
    parts[#parts + 1] = "\\touche{" .. nom_touche(k) .. "}"
  end
  return "`" .. table.concat(parts, "+") .. "`{=latex}"
end

-- Remplace ++…++ dans une ligne, sauf à l'intérieur du code `…`.
local function touches(l)
  if not l:find("++", 1, true) then return l end
  local res, pos = {}, 1
  while true do
    local a, b = l:find("`+", pos)
    local segment = l:sub(pos, (a or #l + 1) - 1)
    res[#res + 1] = segment:gsub("%+%+([%w][%w%-]*[%+%w%-]-)%+%+", combinaison)
    if not a then break end
    local ticks = l:sub(a, b)
    local c, d = l:find(ticks, b + 1, true)       -- fin du code en ligne
    if not c then res[#res + 1] = l:sub(a); break end
    res[#res + 1] = l:sub(a, d)
    pos = d + 1
  end
  return table.concat(res)
end

------------------------------------------------------------------------
-- Soulignement : ^^texte^^  (extension pymdownx.caret)
-- Sert aux clés primaires des schémas relationnels :
--   emprunt (#code_barre, ^^#isbn^^, retour)
------------------------------------------------------------------------

-- Applique f aux portions d'une ligne situées hors du code `…`.
local function hors_code(l, f)
  local res, pos = {}, 1
  while true do
    local a, b = l:find("`+", pos)
    res[#res + 1] = f(l:sub(pos, (a or #l + 1) - 1))
    if not a then break end
    local ticks = l:sub(a, b)
    local c, d = l:find(ticks, b + 1, true)       -- fin du code en ligne
    if not c then res[#res + 1] = l:sub(a); break end
    res[#res + 1] = l:sub(a, d)
    pos = d + 1
  end
  return table.concat(res)
end

-- Remplace ^^…^^ dans une ligne, sauf à l'intérieur du code `…`.
local function soulignes(l)
  if not l:find("^^", 1, true) then return l end
  return hors_code(l, function(s)
    return (s:gsub("%^%^([^%^]+)%^%^", "[%1]{.underline}"))
  end)
end

------------------------------------------------------------------------
-- Guillemets français : « texte »
-- L'espace après « et l'espace avant » deviennent insécables : un
-- guillemet ne se retrouve jamais seul en fin ou en début de ligne.
------------------------------------------------------------------------

local INSECABLE = "\u{A0}"

local function guillemets(l)
  if not (l:find("«", 1, true) or l:find("»", 1, true)) then return l end
  return hors_code(l, function(s)
    return (s:gsub("« ", "«" .. INSECABLE):gsub(" »", INSECABLE .. "»"))
  end)
end

-- Tous les traitements d'une ligne de texte courant.
local function texte_courant(l)
  return touches(guillemets(soulignes(l)))
end

------------------------------------------------------------------------
-- Listes : contenu des éléments aligné sur 4 espaces
-- MkDocs (Python-Markdown) exige que tout ce qui appartient à un élément
-- de liste (paragraphe suivant, code, encadré !!! ou ???) soit indenté de
-- 4 espaces. Pandoc, lui, aligne le contenu sur le texte qui suit la
-- marque : colonne 3 pour « 1. », colonne 2 pour « - ». Un encadré
-- indenté de 4 espaces n'était donc pas reconnu dans une liste (le texte
-- « ::::: » apparaissait dans le PDF). On complète la marque par des
-- espaces pour que le texte commence en colonne 4 : « 1. x » -> « 1.  x »,
-- « - x » -> « -   x ». Le PDF suit alors la même règle que le site.
------------------------------------------------------------------------

local function ligne_horizontale(l)
  return l:match("^ *([-*_]) *%1 *%1[ %-%*_]*$") ~= nil
end

local function puce_alignee(l)
  local ind, marque, espaces, suite = l:match("^( *)(%d+[.)])( +)(%S.*)$")
  if not ind then
    if ligne_horizontale(l) then return l end
    ind, marque, espaces, suite = l:match("^( *)([-*+])( +)(%S.*)$")
  end
  if not ind or #marque + #espaces >= 4 then return l end
  return ind .. marque .. string.rep(" ", 4 - #marque) .. suite
end

------------------------------------------------------------------------
-- 1. Prétraitement du texte : encadrés et onglets -> fenced divs
------------------------------------------------------------------------

local function transforme(lignes)
  local sortie, i = {}, 1
  local en_code, cloture = false, nil
  while i <= #lignes do
    local l = lignes[i]
    local f = l:match("^%s*(```+)") or l:match("^%s*(~~~+)")
    if en_code then
      if f and f:sub(1, 1) == cloture:sub(1, 1) and #f >= #cloture then
        en_code = false
      end
      sortie[#sortie + 1] = l
      i = i + 1
    elseif f then
      en_code, cloture = true, f
      -- ```python linenums="1" title="x.py"  ->  ```{.python .numberLines startFrom="1"}
      local ind, fence, langage, attrs = l:match("^(%s*)([`~]+)%s*([%w%-%+]+)%s+(.-)%s*$")
      if attrs and attrs ~= "" and not attrs:match("^{") then
        local cl = "." .. langage
        local num = attrs:match('linenums="(%d+)"')
        if num then
          cl = cl .. ' .numberLines startFrom="' .. num .. '"'
        end
        l = ind .. fence .. "{" .. cl .. "}"
      end
      sortie[#sortie + 1] = l
      i = i + 1
    else
      local ind, marque, typ, reste = l:match("^( *)([!?][!?][!?]%+?) +([%w%-]+)(.*)$")
      local genre
      if ind and (marque == "!!!" or marque == "???" or marque == "???+") then
        genre = "adm"
      else
        ind, reste = l:match('^( *)===%+? +(".*")%s*$')
        if ind then genre, typ = "tab", "tab" end
      end

      if genre then
        local titre = reste:match('"(.*)"')
        if titre == nil then titre = titres_defaut[typ] or typ end
        titre = texte_courant(titre)
        -- corps : lignes vides ou indentées d'au moins 4 espaces de plus
        local corps, n = {}, #ind + 4
        i = i + 1
        while i <= #lignes do
          local m = lignes[i]
          if m:match("^%s*$") then
            corps[#corps + 1] = ""
          elseif #m:match("^ *") >= n then
            corps[#corps + 1] = m:sub(n + 1)
          else
            break
          end
          i = i + 1
        end
        while #corps > 0 and corps[#corps] == "" do table.remove(corps) end

        sortie[#sortie + 1] = ""
        sortie[#sortie + 1] = ind .. "::::: {.mkd-" .. genre .. ' typ="' .. typ
          .. '" titre="' .. titre:gsub('"', '\\"') .. '"}'
        for _, s in ipairs(transforme(corps)) do
          sortie[#sortie + 1] = (s == "") and "" or (ind .. s)
        end
        sortie[#sortie + 1] = ind .. ":::::"
        sortie[#sortie + 1] = ""
      else
        sortie[#sortie + 1] = texte_courant(puce_alignee(l))
        i = i + 1
      end
    end
  end
  return sortie
end

------------------------------------------------------------------------
-- 2. Rendu LaTeX des encadrés
------------------------------------------------------------------------

local function en_latex(blocs)
  return (pandoc.write(pandoc.Pandoc(blocs), "latex"):gsub("%s+$", ""))
end

-- longtable -> tabular (utilisable dans une tcolorbox)
local function tabular_tex(t)
  local tex = en_latex({ t })
  tex = tex:gsub("\\begin{longtable}%[%]", "\\begin{tabular}")
  tex = tex:gsub("\\bottomrule\\noalign{}\n\\endlastfoot\n", "")
  tex = tex:gsub("\\endhead\n", "")
  tex = tex:gsub("\\end{longtable}", "\\bottomrule\\noalign{}\n\\end{tabular}")
  return tex
end

local function tableau(t)
  local tex = tabular_tex(t)
  return pandoc.RawBlock("latex",
    "\\par\\nopagebreak[4]\\smallskip\\noindent\n" .. tex .. "\n\\par\\smallskip")
end

-- Hors encadré : un tableau de 30 lignes au plus devient insécable
-- (il passe en entier à la page suivante au lieu d'être coupé) et reste
-- attaché à la phrase qui le précède. Au-delà, il peut se couper.
local LIGNES_MAX_INSECABLE = 30

local function nb_lignes(t)
  local n = #t.head.rows + #t.foot.rows
  for _, corps in ipairs(t.bodies) do n = n + #corps.head + #corps.body end
  return n
end

local function tableau_insecable(t)
  if nb_lignes(t) > LIGNES_MAX_INSECABLE then return nil end
  -- pas d'environnement center : il insère une pénalité qui favorise la coupure
  return pandoc.RawBlock("latex",
    "\\par\\nopagebreak[4]\\vspace{\\medskipamount}\n{\\centering\n"
    .. tabular_tex(t) .. "\\par}\n\\vspace{\\medskipamount}")
end

-- Code numéroté : les numéros de ligne sont placés dans la marge gauche du
-- code ; on décale le code pour qu'ils restent dans le fond gris (sinon ils
-- chevauchent le filet des encadrés).
-- Un bloc de code de 25 lignes au plus devient insécable et reste attaché
-- à la phrase qui le précède ; au-delà, il peut se couper.
local LIGNES_MAX_CODE_INSECABLE = 25

local function code_bloc(cb)
  local numerote = cb.classes:includes("numberLines")
  local _, n = cb.text:gsub("\n", "")
  local court = (n + 1) <= LIGNES_MAX_CODE_INSECABLE
  -- filet de sécurité : une ligne de plus de 78 caractères (PEP 8 : 79)
  -- déborderait du cadre ; le bloc est alors imprimé en plus petit
  local long = false
  for ligne in (cb.text .. "\n"):gmatch("(.-)\n") do
    if (utf8.len(ligne) or #ligne) > 78 then long = true end
  end
  if not numerote and not court and not long then return nil end
  local avant, apres = "", ""
  if long then
    avant = "\\begingroup\\fvset{fontsize=\\small}"
    apres = "\\endgroup"
  end
  if court then
    avant = "\\par\\nopagebreak[4]\\noindent\\begin{minipage}{\\linewidth}" .. avant
    apres = apres .. "\\end{minipage}\\par"
  end
  if numerote then
    avant = avant .. "\\begingroup\\fvset{xleftmargin=2.2em, numbersep=6pt}"
    apres = "\\endgroup" .. apres
  end
  return { pandoc.RawBlock("latex", avant), cb, pandoc.RawBlock("latex", apres) }
end

-- Un encadré court devient insécable : il passe en entier à la page suivante
-- au lieu d'être coupé en deux. Au-delà de ce nombre de lignes (estimé),
-- il peut se couper, sinon il risquerait de dépasser la page.
local LIGNES_MAX_ENCADRE_INSECABLE = 20
local CARACTERES_PAR_LIGNE = 85

local function lignes_estimees(blocs)
  local n = 0
  local function texte(b)
    n = n + math.max(1, math.ceil(#pandoc.utils.stringify(b) / CARACTERES_PAR_LIGNE))
  end
  pandoc.Div(blocs):walk({
    Para = texte, Plain = texte,
    CodeBlock = function(cb)
      local _, k = cb.text:gsub("\n", "")
      n = n + k + 2
    end,
    Table = function(t) n = n + 2 end,   -- filets ; les cellules sont comptées comme texte
    Image = function() n = n + 12 end,
  })
  return n
end

local function boite(div)
  local typ = div.attributes.typ
  if not typ or not (div.classes[1] or ""):match("^mkd%-") then return nil end

  local titre = pandoc.read(div.attributes.titre, "markdown").blocks
  local titre_tex = en_latex({ pandoc.Plain(pandoc.utils.blocks_to_inlines(titre)) })

  local env = (div.classes[1] == "mkd-tab") and "mkdtab" or "mkdadm"
  if env == "mkdadm" and lignes_estimees(div.content) <= LIGNES_MAX_ENCADRE_INSECABLE then
    env = "mkdadmfixe"
  end
  local couleur = couleurs[typ] or "admBleu"
  local contenu = pandoc.Div(div.content):walk({ Table = tableau }).content

  local res = { pandoc.RawBlock("latex",
    "\\begin{" .. env .. "}{" .. couleur .. "}{" .. titre_tex .. "}") }
  for _, b in ipairs(contenu) do res[#res + 1] = b end
  res[#res + 1] = pandoc.RawBlock("latex", "\\end{" .. env .. "}")
  return res
end

------------------------------------------------------------------------
-- 3. Images
------------------------------------------------------------------------

-- Un SVG sans largeur explicite est affiché à sa taille naturelle :
-- la largeur de son viewBox, en points (unité des SVG produits depuis TikZ).
-- Ainsi, le texte de tous les schémas a la même taille.
-- Au-delà de la largeur de la page, il est réduit à 100 %.
local LARGEUR_PAGE_PT = 480
local ECHELLE_SVG = 1.0      -- 1.1 ou 1.2 pour des schémas un peu plus grands

local function largeur_svg(chemin)
  local f = io.open(chemin, "r")
  if not f then return nil end
  local debut = f:read(4000) or ""
  f:close()
  local vb = debut:match('<svg[^>]-viewBox="([^"]+)"')
  if not vb then return nil end
  local _, _, w = vb:match("([%d%.%-]+)[%s,]+([%d%.%-]+)[%s,]+([%d%.]+)")
  return tonumber(w)
end

local function image(img)
  if img.attributes.width or img.attributes.height then return nil end
  if not img.src:lower():match("%.svg$") then return nil end
  local w = largeur_svg(img.src)
  if not w then return nil end
  w = w * ECHELLE_SVG
  if w > LARGEUR_PAGE_PT then
    img.attributes.width = "100%"
  else
    img.attributes.width = string.format("%.1fpt", w)
  end
  return img
end

-- Le texte alternatif (invisible dans MkDocs) ne devient pas une légende.
-- Mettre « legendes: true » dans l'en-tête YAML pour garder les légendes.
local function figure_sans_legende(fig)
  local res = { pandoc.RawBlock("latex", "\\begin{center}") }
  for _, b in ipairs(fig.content) do
    if b.t == "Plain" then b = pandoc.Para(b.content) end
    res[#res + 1] = b
  end
  res[#res + 1] = pandoc.RawBlock("latex", "\\end{center}")
  return res
end

------------------------------------------------------------------------
-- 4. LaTeX caché dans un commentaire HTML
------------------------------------------------------------------------

-- <!-- latex: \newpage -->  : invisible sur le site MkDocs,
-- transmis tel quel à LaTeX dans le PDF. Les autres commentaires sont ignorés.
local function latex_cache(contenu)
  return contenu:match("^%s*<!%-%-%s*latex:%s*(.-)%s*%-%->%s*$")
end

local function commentaire_bloc(b)
  if b.format ~= "html" then return nil end
  local tex = latex_cache(b.text)
  if tex then return pandoc.RawBlock("latex", tex) end
end

local function commentaire_ligne(i)
  if i.format ~= "html" then return nil end
  local tex = latex_cache(i.text)
  if tex then return pandoc.RawInline("latex", tex) end
end

------------------------------------------------------------------------
-- 5. Version élève : retrait des corrections
------------------------------------------------------------------------

local function vaut_non(s)
  s = s:lower()
  return s == "false" or s == "non" or s == "no" or s == "0"
end

local function vaut_oui(s)
  s = s:lower()
  return s == "true" or s == "oui" or s == "yes" or s == "1"
end

-- Vrai seulement si la variable d'environnement CORRECTIONS ou, à défaut,
-- l'en-tête YAML demande d'imprimer les corrections. La variable l'emporte.
-- Sans l'une ni l'autre, ou avec une valeur non reconnue : version élève.
local function corrections_imprimees(meta)
  local env = os.getenv("CORRECTIONS")
  if env and env ~= "" then
    if vaut_oui(env) then return true end
    if not vaut_non(env) then
      io.stderr:write("mkdocs.lua : CORRECTIONS=" .. env
        .. " non reconnu (oui/non) ; version élève\n")
    end
    return false
  end
  local v = meta.corrections
  if v == true then return true end
  if v == nil or v == false then return false end
  return vaut_oui(pandoc.utils.stringify(v))
end

-- Supprime les encadrés success, où qu'ils soient (y compris dans un autre
-- encadré). Doit passer avant boite, qui transforme les encadrés en LaTeX.
local function sans_corrections(div)
  if div.classes[1] == "mkd-adm" and div.attributes.typ == "success" then
    return {}
  end
end

------------------------------------------------------------------------
-- 6. Métadonnées du PDF
------------------------------------------------------------------------

-- Retire les emoji et symboles d'un titre : « 🛠️ Bilan » -> « Bilan ».
local function sans_emoji(s)
  local res = {}
  for _, c in utf8.codes(s) do
    if c < 0x2190 and c ~= 0x200D then       -- lettres, chiffres, ponctuation
      res[#res + 1] = utf8.char(c)
    end
  end
  return (table.concat(res):gsub("^%s+", ""):gsub("%s+$", ""):gsub("%s%s+", " "))
end

local function premier_titre(doc)
  for _, b in ipairs(doc.blocks) do
    if b.t == "Header" and b.level == 1 then
      return sans_emoji(pandoc.utils.stringify(b.content))
    end
  end
end

local function texte_meta(v)
  return v and pandoc.utils.stringify(v) or nil
end

-- Variables lues par le modèle LaTeX de pandoc (\hypersetup) :
-- title-meta, author-meta, subject, keywords.
local function metadonnees_pdf(doc)
  local m = doc.meta
  local titre = texte_meta(m["titre-pdf"]) or texte_meta(m.title) or premier_titre(doc)
  if titre and titre ~= "" then
    m["title-meta"] = pandoc.MetaString(titre)
  end
  m["author-meta"] = pandoc.MetaString(texte_meta(m["auteur-pdf"])
    or texte_meta(m.author) or METADONNEES_PDF.auteur)
  m.subject = pandoc.MetaString(texte_meta(m["sujet-pdf"])
    or texte_meta(m.subject) or METADONNEES_PDF.sujet)
  local mc = texte_meta(m["mots-cles-pdf"])
  if mc then m.keywords = pandoc.MetaList({ pandoc.MetaString(mc) }) end
end

------------------------------------------------------------------------
-- 7. Lecteur
------------------------------------------------------------------------

------------------------------------------------------------------------
-- 5 bis. Coups de pouce : retirés du PDF par défaut
------------------------------------------------------------------------
-- Un coup de pouce est un encadré tip dont le titre commence par
-- « Coup de pouce » (charte, section 2). Il est retiré du PDF, sauf :
--   - pour un seul tirage, sans toucher au fichier :
--       COUPS_DE_POUCE=oui pandoc -d cours fiche.md -o fiche_aide.pdf
--   - pour un document qui s'imprime toujours avec ses coups de pouce :
--       « coups-de-pouce: true » dans son en-tête YAML.
-- Comme pour CORRECTIONS, la variable d'environnement l'emporte sur l'en-tête.
-- (vaut_oui est définie en section 5.)

local function coups_de_pouce_imprimes(meta)
  local env = os.getenv("COUPS_DE_POUCE")
  if env and env ~= "" then return vaut_oui(env) end
  local v = meta["coups-de-pouce"]
  if v == nil or v == false then return false end
  if v == true then return true end
  return vaut_oui(pandoc.utils.stringify(v))
end

local nb_coups_de_pouce_retires = 0

-- Doit passer avant boite, qui transforme les encadrés en LaTeX.
local function sans_coups_de_pouce(div)
  if div.classes[1] == "mkd-adm" and div.attributes.typ == "tip"
      and (div.attributes.titre or ""):match("^Coup de pouce") then
    nb_coups_de_pouce_retires = nb_coups_de_pouce_retires + 1
    return {}
  end
end

function Reader(input, opts)
  local texte = tostring(input)
  local lignes = {}
  for l in (texte .. "\n"):gmatch("(.-)\r?\n") do lignes[#lignes + 1] = l end

  local doc = pandoc.read(table.concat(transforme(lignes), "\n"), "markdown", opts)
  if not coups_de_pouce_imprimes(doc.meta) then
    doc = doc:walk({ Div = sans_coups_de_pouce })
    if nb_coups_de_pouce_retires > 0 then
      io.stderr:write("mkdocs.lua : " .. nb_coups_de_pouce_retires
        .. " coup(s) de pouce retiré(s) ; COUPS_DE_POUCE=oui pour les imprimer\n")
    end
  end
  -- La décision est transmise aux filtres (examen.lua) par la métadonnée
  -- corrections-imprimees : un seul endroit décide, le lecteur.
  local corrige = corrections_imprimees(doc.meta)
  doc.meta["corrections-imprimees"] = corrige
  if corrige then
    io.stderr:write("mkdocs.lua : CORRIGÉ, corrections imprimées (à ne pas publier)\n")
  else
    doc = doc:walk({ Div = sans_corrections })
    io.stderr:write("mkdocs.lua : version élève, corrections retirées\n")
  end
  doc = doc:walk({ RawBlock = commentaire_bloc, RawInline = commentaire_ligne })
  doc = doc:walk({ Image = image })
  local legendes = doc.meta.legendes
  if not (legendes == true or (legendes and pandoc.utils.stringify(legendes) == "true")) then
    doc = doc:walk({ Figure = figure_sans_legende })
  end
  doc = doc:walk({ CodeBlock = code_bloc })
  -- tableaux hors encadrés (ceux des encadrés sont traités par boite)
  doc = doc:walk({
    traverse = "topdown",
    Div = function(d) if (d.classes[1] or ""):match("^mkd%-") then return d, false end end,
    Table = tableau_insecable,
  })
  doc = doc:walk({ Div = boite })

  metadonnees_pdf(doc)

  -- réglages par défaut, seulement si l'en-tête du fichier ne les précise pas
  for cle, val in pairs(MISE_EN_PAGE) do
    if doc.meta[cle] == nil then
      doc.meta[cle] = (type(val) == "boolean") and val or pandoc.MetaString(val)
    end
  end

  -- ajout du préambule sans écraser le header-includes du fichier
  -- preambule.tex, dans le dossier de pandoc : LaTeX commun ajouté par l'utilisateur
  local perso = ""
  local dossier = PANDOC_STATE and PANDOC_STATE.user_data_dir
  if dossier then
    local f = io.open(dossier .. "/preambule.tex", "r")
    if f then perso = "\n" .. f:read("a"); f:close() end
  end
  local bloc = pandoc.MetaBlocks({ pandoc.RawBlock("latex", PREAMBULE .. perso) })
  local hi = doc.meta["header-includes"]
  if hi == nil then
    doc.meta["header-includes"] = pandoc.MetaList({ bloc })
  elseif pandoc.utils.type(hi) == "List" then
    table.insert(hi, 1, bloc)
  else
    doc.meta["header-includes"] = pandoc.MetaList({ bloc, hi })
  end
  return doc
end
