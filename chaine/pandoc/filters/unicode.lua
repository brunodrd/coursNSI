local symbols = {
  ["≠"] = true,
  ["✓"] = true,
  ["✗"] = true
}

local function replace_symbols(text)
  local result = {}
  local buffer = ""

  local function flush_buffer()
    if buffer ~= "" then
      table.insert(result, pandoc.Str(buffer))
      buffer = ""
    end
  end

  for _, codepoint in utf8.codes(text) do
    local char = utf8.char(codepoint)

    if symbols[char] then
      flush_buffer()

      table.insert(
        result,
        pandoc.RawInline(
          "latex",
          "{\\symbolfont " .. char .. "}"
        )
      )
    else
      buffer = buffer .. char
    end
  end

  flush_buffer()
  return result
end

function Str(el)
  if not FORMAT:match("latex") then
    return nil
  end

  for char, _ in pairs(symbols) do
    if el.text:find(char, 1, true) then
      return replace_symbols(el.text)
    end
  end

  return nil
end
