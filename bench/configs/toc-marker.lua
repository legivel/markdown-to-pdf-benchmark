-- best-effort Pandoc config: drop a paragraph that is only the [TOC] request (Pandoc builds its
-- contents list from --toc instead, at the start of the document).
function Para(el)
  if #el.content == 1 and el.content[1].t == "Str" and el.content[1].text == "[TOC]" then
    return {}
  end
end
