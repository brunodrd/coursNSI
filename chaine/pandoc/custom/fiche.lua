-- fiche.lua — habillage « fiche » : s'applique APRÈS le lecteur mkdocs.lua
--
-- Réglages possibles dans l'en-tête YAML d'un document :
--   niveau: NSI – Terminale      texte du bandeau (défaut ci-dessous)
--   author: Prénom NOM           auteur du bandeau
--   bandeau: sobre               sans aplat de couleur (noir et blanc)
--   impression: nb               noir et blanc : encadrés distingués par leur
--                                forme (posé par « pandoc -d fiche-nb »)
--   sommaire: non                pas de sommaire (fiche courte)
--   numerotation: romaine        I, I.1… au lieu de 1, 1.1 (attention aux
--                                renvois « section 4.2 » écrits dans le texte)

local NIVEAU_DEFAUT = "Spécialité NSI"
local AUTEUR_DEFAUT = "Bruno DARID"

-- Couleur posée par mkdocs.lua -> famille d'encadré de la fiche
local FAMILLES = {
  admBleu = "cours",  admCyan = "cours",  admVert = "cours",
  admVertClair = "exercice", admViolet = "exercice",
  admTurquoise = "remarque", admOrange = "remarque", admGris = "remarque",
  admRouge = "danger",
}

local NOMS_LANGAGES = {
  python = "Python", pycon = "Console Python", sql = "SQL", bash = "Shell",
  nasm = "Assembleur", html = "HTML", css = "CSS", javascript = "JavaScript",
  json = "JSON", yaml = "YAML", c = "C", ocaml = "OCaml",
}

local function latex(inlines)
  local s = pandoc.write(pandoc.Pandoc({ pandoc.Plain(inlines) }), "latex")
  return (s:gsub("%s+$", ""))
end
local function brut(s) return pandoc.RawBlock("latex", s) end

------------------------------------------------------------------------
-- Emoji : retirés des titres (pas du texte courant)
------------------------------------------------------------------------
local function est_emoji(c)
  return (c >= 0x1F000 and c <= 0x1FAFF) or (c >= 0x2600 and c <= 0x27BF)
    or (c >= 0x2B00 and c <= 0x2BFF) or (c >= 0x2300 and c <= 0x23FF)
    or c == 0xFE0F or c == 0x200D or c == 0x20E3
end
local function sans_emoji(texte)
  local t = {}
  for _, c in utf8.codes(texte) do
    if not est_emoji(c) then t[#t + 1] = utf8.char(c) end
  end
  return table.concat(t)
end
local function nettoie(inlines)
  local r = pandoc.Inlines(inlines):walk({
    Str = function(s)
      local t = sans_emoji(s.text)
      if t == "" then return {} end
      s.text = t
      return s
    end })
  -- espaces en tête et espaces doubles laissés par le retrait
  local propre = pandoc.Inlines({})
  for _, x in ipairs(r) do
    local espace = x.t == "Space" or x.t == "SoftBreak"
    if not (espace and (#propre == 0 or propre[#propre].t == "Space")) then
      propre:insert(x)
    end
  end
  return propre
end

------------------------------------------------------------------------
-- Encadrés : \begin{mkdadm}{couleur}{titre} -> environnements de la fiche
------------------------------------------------------------------------
local function est_correction(titre)
  local t = pandoc.text.lower(titre)
  -- titres types de la charte, section 2 (le titre arrive en LaTeX :
  -- l'apostrophe peut y être droite ou courbe)
  return t:match("^réponse") or t:match("^correction") or t:match("^corrigé")
    or t:match("^solution") or t:match("^éléments? de correction")
    or t:match("^ce qu.+ en retenir")
end

local function encadres(blocs)
  local res, pile = pandoc.Blocks({}), {}
  for _, b in ipairs(blocs) do
    local tex = b.t == "RawBlock" and b.format:match("tex") and b.text
    local avant, couleur, titre, apres, insecable
    if tex then
      -- deux environnements dans mkdocs.lua : mkdadm (peut se couper) et
      -- mkdadmfixe (encadré court, insécable)
      local d, f, fixe = tex:find("\\begin{mkdadm(f?i?x?e?)}")
      if d and not tex:find("\\end{mkdadm", 1, true) then
        avant, apres = tex:sub(1, d - 1), tex:sub(f + 1):gsub("^%b[]", "")
        couleur, titre, apres = apres:match("^%s*{([%w]+)}%s*(%b{})(.*)$")
        insecable = fixe == "fixe"
      end
    end
    if couleur then
      titre = sans_emoji(titre:sub(2, -2)):gsub("^%s+", "")
      local famille = FAMILLES[couleur] or "cours"
      if couleur == "admVert" and est_correction(titre) then
        famille = "correction"
      end
      local option = insecable and "[unbreakable]" or ""
      if famille == "correction" and insecable then
        famille, option = "correctionfixe", ""
      end
      pile[#pile + 1] = famille
      if avant:match("%S") then res:insert(brut(avant)) end
      res:insert(brut("\\begin{fiche" .. famille .. "}" .. option .. "{" .. titre .. "}"))
      if apres:gsub("^%s*%%", ""):match("%S") then res:insert(brut(apres)) end
    elseif tex and #pile > 0 and tex:find("\\end{mkdadm", 1, true) then
      local fam = table.remove(pile)
      res:insert(brut((tex:gsub("\\end{mkdadmf?i?x?e?}", "\\end{fiche" .. fam .. "}", 1))))
    else
      res:insert(b)
    end
  end
  -- titre « au fil du texte » : collé au premier paragraphe de l'encadré
  for i = 1, #res - 1 do
    local b, suivant = res[i], res[i + 1]
    if b.t == "RawBlock" and b.text:match("^\\begin{fiche") then
      if suivant.t == "Para" or suivant.t == "Plain" then
        suivant.content:insert(1, pandoc.RawInline("latex", "\\fichetitre "))
      else
        b.text = b.text .. "\n\\fichetitreseul"
      end
    end
  end
  return res
end

------------------------------------------------------------------------
-- Code : étiquette du langage
------------------------------------------------------------------------
local function code(b)
  local nom = NOMS_LANGAGES[b.classes[1] or ""]
  return { brut("\\def\\fichelangage{" .. (nom or "") .. "}"), b }
end

------------------------------------------------------------------------
-- Titres : niveaux recalés, numéros du source repris tels quels
------------------------------------------------------------------------
local COMPTEURS = { "section", "subsection", "subsubsection" }

local function titres(doc)
  local mini = 6
  doc:walk({ Header = function(h) mini = math.min(mini, h.level) end })
  return doc:walk({ Header = function(h)
    h.level = h.level - mini + 1
    h.content = nettoie(h.content)
    local res = {}
    local premier = h.content[1]
    local num = premier and premier.t == "Str"
      and premier.text:match("^(%d[%d%.]*)%.?$")
    local parts = {}
    if num then for n in num:gmatch("%d+") do parts[#parts + 1] = tonumber(n) end end
    if num and #parts == h.level and h.level <= 3 then
      h.content = nettoie({ table.unpack(h.content, 2) })
      for i, n in ipairs(parts) do
        if i == #parts then n = n - 1 end
        res[#res + 1] = brut("\\setcounter{" .. COMPTEURS[i] .. "}{" .. n .. "}")
      end
      res[#res + 1] = h
    else
      h.classes:insert("unnumbered")
      res[#res + 1] = h
      if h.level <= 2 then
        res[#res + 1] = brut("\\markright{" .. latex(h.content) .. "}")
      end
    end
    return res
  end })
end

------------------------------------------------------------------------
-- Pas de « title: » mais un unique titre « # » : il devient le titre du bandeau
local function titre_depuis_h1(doc)
  if doc.meta.title then return doc end
  local n, rang = 0, nil
  for i, b in ipairs(doc.blocks) do
    if b.t == "Header" and b.level == 1 then n = n + 1; rang = rang or i end
  end
  if n == 1 then
    doc.meta.title = pandoc.MetaInlines(doc.blocks[rang].content)
    doc.blocks:remove(rang)
  end
  return doc
end

function Pandoc(doc)
  doc = titre_depuis_h1(doc)
  doc = titres(doc)
  doc = doc:walk({ CodeBlock = code })
  doc = doc:walk({ Blocks = encadres })
  -- filets « --- » : inutiles, les titres structurent déjà la page
  doc = doc:walk({ HorizontalRule = function() return {} end })

  local m = doc.meta
  local function meta(cle, defaut)
    return m[cle] and latex(pandoc.Inlines(pandoc.utils.stringify(m[cle]))) or defaut
  end
  if m.title and pandoc.utils.type(m.title) == "Inlines" then
    m.title = pandoc.MetaInlines(nettoie(m.title))
  end
  if not m.author then m.author = pandoc.MetaInlines(pandoc.Inlines(AUTEUR_DEFAUT)) end

  -- fiche.tex est ajouté en DERNIER : il l'emporte sur les styles de mkdocs.lua
  -- sans effacer le header-includes du document
  local dossier = pandoc.path.directory(PANDOC_SCRIPT_FILE)
  local f = assert(io.open(pandoc.path.join({ dossier, "fiche.tex" }), "r"))
  local style = f:read("a"); f:close()
  style = style .. "\n\\def\\ficheniveau{" .. meta("niveau", NIVEAU_DEFAUT) .. "}\n"
  if m.numerotation and pandoc.utils.stringify(m.numerotation) == "romaine" then
    style = style .. "\\renewcommand{\\thesection}{\\Roman{section}}\n"
  end
  local nb = m.impression and pandoc.utils.stringify(m.impression) == "nb"
  if nb then
    style = style .. "\\fichenoiretblanc\n"
    if not m.bandeau then m.bandeau = "sobre" end
    for _, c in ipairs({ "linkcolor", "urlcolor" }) do
      m[c] = pandoc.MetaInlines(pandoc.Inlines("black"))
    end
  end
  if m.bandeau and pandoc.utils.stringify(m.bandeau) == "sobre" then
    style = style .. "\\let\\fichebandeau\\fichebandeausobre\n"
  end
  local som = m.sommaire
  if som == false or (som and pandoc.utils.stringify(som) == "non") then
    style = style .. "\\renewcommand{\\tableofcontents}{}\n"
  end
  local bloc = pandoc.MetaBlocks({ brut(style) })
  local hi = m["header-includes"]
  if hi == nil then
    m["header-includes"] = pandoc.MetaList({ bloc })
  elseif pandoc.utils.type(hi) == "List" then
    hi:insert(bloc); m["header-includes"] = hi
  else
    m["header-includes"] = pandoc.MetaList({ hi, bloc })
  end
  return doc
end
