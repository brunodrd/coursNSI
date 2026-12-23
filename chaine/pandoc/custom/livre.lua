-- livre.lua — filtre du profil « livre » : assemble des feuilles d'exercices
--
-- Appelé par chaine/livre_exercices.sh, jamais à la main :
--     pandoc -d livre vide.md -M livre-plan=plan.tsv -M livre-version=… -o livre.pdf
--
-- Chaque feuille a déjà été lue par mkdocs.lua (version élève) et rangée en
-- JSON pandoc. Le plan (plan.tsv) donne, une ligne par feuille, dans l'ordre
-- de la navigation du site, séparés par des tabulations :
--     n° de chapitre · titre du chapitre · nom (C3E2) · dossier · fichier JSON · provisoire (0/1)
--
-- Ce filtre :
--   - ouvre un chapitre (numéro du site, en chiffres romains) à chaque changement ;
--   - fait du titre « # » de chaque feuille une section numérotée (Feuille III.2),
--     sans son emoji ; les titres de la feuille descendent d'un niveau, sans numéro,
--     si bien que les exercices gardent leur numéro d'origine ;
--   - rend les chemins d'images absolus ; une image animée (GIF), que LaTeX ne
--     sait pas imprimer, est remplacée par son texte alternatif ;
--   - remplace un lien vers un fichier du site (.md, .py, .csv…) par son texte :
--     imprimé, il ne mènerait nulle part ;
--   - place la page de titre et la table des matières ; avec -M livre-couverture=image,
--     la page de titre est cette image, en pleine page (voir livre.tex).
-- Il ne décide rien des corrections : c'est mkdocs.lua, en amont, qui les retire.

local function lire(chemin)
  local f = assert(io.open(chemin, "r"), "livre.lua : fichier introuvable " .. chemin)
  local t = f:read("a"); f:close(); return t
end

local function meta_texte(m, cle, defaut)
  local v = m[cle]
  if v == nil then return defaut end
  return pandoc.utils.stringify(v)
end

-- Échappe un texte pour LaTeX (titre, version…)
local function tex(s)
  return (s:gsub("[\\{}$&#^_%%~]", function(c)
    if c == "\\" then return "\\textbackslash{}" end
    if c == "^" then return "\\^{}" end
    if c == "~" then return "\\~{}" end
    return "\\" .. c
  end))
end

-- Retire emoji et symboles en tête de titre (« ✏️ Exercices » -> « Exercices »)
local function est_emoji(s)
  for _, c in utf8.codes(s) do
    if c < 0x2190 and c ~= 0x200D then return false end
  end
  return true
end

local function sans_emoji_tete(inlines)
  local res = pandoc.Inlines({})
  local debut = true
  for _, il in ipairs(inlines) do
    if debut and ((il.t == "Str" and est_emoji(il.text)) or il.t == "Space") then
      -- ignoré
    else
      debut = false
      res:insert(il)
    end
  end
  return res
end

local function absolu(chemin) return chemin:match("^/") or chemin:match("^%a+://") end

-- Transforme une feuille (document pandoc) en blocs du livre
local function feuille(doc, nom, dossier, provisoire)
  local premier = true
  doc = doc:walk({
    Header = function(h)
      h.identifier = nom .. "-" .. h.identifier
      if h.level == 1 and premier then
        premier = false
        h.level = 2
        h.content = sans_emoji_tete(h.content)
        return h
      end
      h.level = math.min(h.level + 1, 6)
      if h.level < 3 then h.level = 3 end         -- un 2e titre « # » reste dans la feuille
      h.classes:insert("unnumbered")
      h.classes:insert("unlisted")
      return h
    end,
    Image = function(img)
      if img.src:lower():match("%.gif$") then
        local alt = pandoc.utils.stringify(img.caption)
        if alt == "" then alt = "animation" end
        return pandoc.Emph({ pandoc.Str("[Animation visible sur le site] " .. alt) })
      end
      if not absolu(img.src) then img.src = dossier .. "/" .. img.src end
      return img
    end,
    Link = function(l)
      if l.target:match("^%a+:") or l.target:match("^#") then return nil end
      if l.classes:includes("md-button") then
        local fichier = l.target:match("([^/]+)$") or l.target
        return pandoc.Emph({ pandoc.Str("Fichier "), pandoc.Code(fichier),
          pandoc.Str(" (sur le site)."), pandoc.Space() })
      end
      return l.content
    end,
  })
  local blocs = pandoc.Blocks({})
  local titre_vu = false
  for _, b in ipairs(doc.blocks) do
    blocs:insert(b)
    if not titre_vu and b.t == "Header" and b.level == 2 then
      titre_vu = true
      if provisoire then
        blocs:insert(pandoc.RawBlock("latex",
          "\\begin{mkdadmfixe}{admOrange}{Feuille provisoire}\n"
          .. "Chapitre en cours de réécriture : cette feuille n'est pas encore "
          .. "au format des autres.\n\\end{mkdadmfixe}"))
      end
    end
  end
  return blocs
end

function Pandoc(doc)
  local m = doc.meta
  local plan = meta_texte(m, "livre-plan")
  if not plan then
    io.stderr:write("livre.lua : aucun plan (-M livre-plan=…) : document laissé tel quel\n")
    return nil
  end

  local corps = pandoc.Blocks({})
  local meta_feuille, entetes, vus = nil, pandoc.List({}), {}
  local chap_courant, nb = nil, 0

  for ligne in lire(plan):gmatch("[^\n]+") do
    local num, titre_chap, nom, dossier, json, prov =
      ligne:match("^([^\t]*)\t([^\t]*)\t([^\t]*)\t([^\t]*)\t([^\t]*)\t([^\t]*)$")
    assert(num, "livre.lua : ligne de plan illisible : " .. ligne)
    local d = pandoc.read(lire(json), "json")
    nb = nb + 1

    -- en-têtes LaTeX des feuilles (préambule commun), sans doublon
    meta_feuille = meta_feuille or d.meta
    local hi = d.meta["header-includes"]
    if hi then
      if pandoc.utils.type(hi) ~= "List" then hi = { hi } end
      for _, h in ipairs(hi) do
        local morceaux = {}
        pandoc.Pandoc(pandoc.utils.type(h) == "Blocks" and h or { pandoc.Plain(h) })
          :walk({ RawBlock = function(r) morceaux[#morceaux + 1] = r.text end,
                  RawInline = function(r) morceaux[#morceaux + 1] = r.text end })
        local cle = table.concat(morceaux, "\n") .. pandoc.utils.stringify(h)
        if not vus[cle] then vus[cle] = true; entetes:insert(h) end
      end
    end

    if num ~= chap_courant then
      chap_courant = num
      corps:insert(pandoc.RawBlock("latex", "\\setcounter{chapter}{" .. (tonumber(num) - 1) .. "}"))
      corps:insert(pandoc.Header(1, titre_chap, { id = "chap-" .. num }))
    else
      corps:insert(pandoc.RawBlock("latex", "\\clearpage"))
    end
    corps:extend(feuille(d, nom, dossier, prov == "1"))
  end

  -- métadonnées : celles des feuilles (marges, langue, police…), puis celles du livre
  local titre = meta_texte(m, "livre-titre", "Livre d'exercices")
  local niveau = meta_texte(m, "livre-niveau", "NSI")
  for k, v in pairs(meta_feuille or {}) do
    if m[k] == nil then m[k] = v end
  end
  local livre_tex = PANDOC_STATE.user_data_dir .. "/custom/livre.tex"
  entetes:insert(pandoc.MetaBlocks({ pandoc.RawBlock("latex", lire(livre_tex)) }))
  m["header-includes"] = pandoc.MetaList(entetes)
  m["title-meta"] = pandoc.MetaString(titre .. " – " .. niveau)
  m.title = nil

  local version = meta_texte(m, "livre-version", "")
  local bas = tex("Version élève, sans corrections · " .. version)
  local couverture = meta_texte(m, "livre-couverture")
  local page_titre
  if couverture then
    -- image fournie (titre, niveau, année, auteur déjà dessinés dessus)
    page_titre = "\\livrecouverture{" .. couverture .. "}{"
      .. meta_texte(m, "livre-couverture-fond", "1C2939") .. "}{" .. bas .. "}"
  else
    page_titre = "\\livrepagetitre{" .. tex(titre) .. "}{" .. tex(niveau) .. "}{"
      .. tex(meta_texte(m, "livre-annee", "")) .. "}{"
      .. tex(meta_texte(m, "livre-auteur", meta_texte(m, "author-meta", ""))) .. "}{" .. bas .. "}"
  end
  local debut = pandoc.Blocks({
    pandoc.RawBlock("latex",
      "\\renewcommand{\\livrepied}{" .. tex(niveau .. " – " .. titre) .. "}\n"
      .. "\\renewcommand{\\livreversion}{" .. tex(version) .. "}\n"
      .. page_titre .. "\n"
      .. "\\tableofcontents"),
  })
  debut:extend(corps)
  io.stderr:write("livre.lua : " .. nb .. " feuille(s) assemblée(s)\n")
  return pandoc.Pandoc(debut, m)
end
