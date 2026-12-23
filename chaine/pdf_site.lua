-- pdf_site.lua : adapte au papier ce qui n'existe que sur le site
-- Filtre ajouté par pdf_chapitre.sh (après fiche.lua) ; rien à installer.
--
--   1. liens relatifs (C5E1.md, doc/fruits.csv…) -> adresse complète du site,
--      sinon ils mènent à une page introuvable depuis le PDF ;
--   2. simulateur intégré (<iframe>)             -> lien vers le simulateur ;
--   3. éditeur Python {{ IDE('dossier/nom') }}   -> code À COMPLÉTER donné aux
--      élèves (docs/scripts/dossier/nom.py), jamais nom_corr.py ;
--   4. ligne de code de plus de 78 caractères    -> coupée à une espace, au lieu
--      de sortir de la page (paquet fvextra, chargé seulement si besoin).
--
-- Métadonnées attendues : site-url (se termine par /), site-dossier (NSI1/C5),
-- site-page (C5C1), site-docs (chemin absolu du dossier docs).

local URL, DOSSIER, PAGE, DOCS

-- "../C5/C5C1.md#x" depuis NSI1/C7 -> "<URL>NSI1/C5/C5C1.html#x"
local function adresse(cible)
  if cible == "" or cible:match("^%a[%w+.-]*:") or cible:match("^\\?#")
      or cible:match("^//") then return nil end
  local chemin, ancre = cible:match("^([^#]*)(.*)$")
  local fin = chemin:match("\\$") and "\\" or ""        -- « \# » dans du LaTeX
  chemin = chemin:gsub("\\$", ""):gsub("%.md$", ".html")
  local parts = {}
  local complet = chemin:match("^/") and chemin or (DOSSIER .. "/" .. chemin)
  for p in complet:gmatch("[^/]+") do
    if p == ".." then table.remove(parts)
    elseif p ~= "." then parts[#parts + 1] = p end
  end
  return URL .. table.concat(parts, "/") .. fin .. ancre
end

local function lien(l)
  local a = adresse(l.target)
  if a then l.target = a; return l end
end

local function simulateur(texte)
  local src = texte:match('<iframe[^>]-src="([^"]+)"')
  if not src then return nil end
  return { pandoc.Str("Simulateur"), pandoc.Space(), pandoc.Str("en"), pandoc.Space(),
    pandoc.Str("ligne :"), pandoc.Space(),
    pandoc.Link(src:match("^%a+://([^/?]+)") or src, adresse(src) or src) }
end

local function bloc_brut(b)
  if b.format == "html" then
    local s = simulateur(b.text)
    if s then return pandoc.Para(s) end
  elseif b.format == "latex" then
    -- tableaux déjà traduits en LaTeX par mkdocs.lua
    b.text = b.text:gsub("\\href{([^{}]*)}", function(c)
      local a = adresse(c)
      return a and ("\\href{" .. a .. "}") or nil
    end)
    return b
  end
end

local function ligne_brute(i)
  if i.format == "html" then return simulateur(i.text) end
end

local function editeur(p)
  local nom = pandoc.utils.stringify(p):match("^{{%s*IDE%w*%(%s*[^%w]*([%w_/%-]+)")
  if not nom then return nil end
  if nom:match("_corr") then error("pdf_site.lua : corrigé demandé : " .. nom) end
  local f = io.open(DOCS .. "/scripts/" .. nom .. ".py", "r")
  if not f then error("pdf_site.lua : script introuvable : scripts/" .. nom .. ".py") end
  local code = "\n" .. f:read("a"):gsub("%s+$", "")
  f:close()
  -- seulement la dernière fonction : les précédentes sont fournies
  local debut, i = 1, 0
  while true do
    i = code:find("\ndef ", i + 1, true)
    if not i then break end
    debut = i
  end
  return {
    pandoc.Para({ pandoc.Str("À compléter dans l'"),
      pandoc.Link("éditeur de la page web", URL .. DOSSIER .. "/" .. PAGE .. ".html"),
      pandoc.Str("\u{A0}:") }),
    pandoc.CodeBlock((code:sub(debut):gsub("^\n+", "")), { class = "python" }),
  }
end

function Pandoc(doc)
  local function lire(cle)
    local v = doc.meta[cle]
    if not v then error("pdf_site.lua : métadonnée absente : " .. cle) end
    return pandoc.utils.stringify(v)
  end
  URL, DOSSIER, PAGE, DOCS =
    lire("site-url"), lire("site-dossier"), lire("site-page"), lire("site-docs")
  doc = doc:walk({ Link = lien })          -- d'abord les liens du source
  doc = doc:walk({ Para = editeur, RawBlock = bloc_brut, RawInline = ligne_brute })
  local longue = false
  doc:walk({ CodeBlock = function(cb)
    for l in (cb.text .. "\n"):gmatch("(.-)\n") do
      if (utf8.len(l) or #l) > 78 then longue = true end
    end
  end })
  if longue then
    doc.blocks:insert(1, pandoc.RawBlock("latex", "\\fvset{breaklines=true}"))
    local hi = doc.meta["header-includes"]
    local ajout = pandoc.MetaBlocks({ pandoc.RawBlock("latex", "\\usepackage{fvextra}") })
    if pandoc.utils.type(hi) == "List" then hi:insert(ajout)
    else hi = pandoc.MetaList({ hi, ajout }) end
    doc.meta["header-includes"] = hi
  end
  return doc
end
