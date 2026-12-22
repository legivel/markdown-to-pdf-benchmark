#!/bin/sh
# One conversion, Markdown in, PDF out, as a user runs it. Usage: convert.sh <tool> <config> <in.md> <out.pdf>
# Tools: pandoc-typst, pandoc-weasyprint, md-to-pdf, chrome-print. Configs: default, best-effort (every tool, run 3),
# best-effort-static-fonts (run 4: best-effort with the static Noto instances of bench/fonts-static instead of
# the installed variable files; the audit of run 3 finding 6).
# Every config sets the page setup and the Noto font set of METHOD.md (configs/).
# Run 4, tagging and bookmarks (finding 2): Typst tags and writes the outline by default (`typst compile --help`:
# "By default ... a tagged PDF document is written"); WeasyPrint best-effort adds --pdf-tags ("tag PDF for
# accessibility", `weasyprint --help`) and writes bookmarks from headings by default; md-to-pdf and Chrome best-effort set
# Puppeteer's outline and tagged options (configs/md-to-pdf-best.cjs, chrome-lib.mjs).
# Run 6 (the audit of run 4 finding 2, and the header_footer scope gap):
# - WeasyPrint best-effort adds --pdf-variant pdf/ua-2, its documented PDF/UA option (`weasyprint --help`). Typst's
#   (--pdf-standard ua-1; Typst 0.15 offers ua-1 only) checks the rules itself and writes no PDF when the document
#   breaks them. The plain corpus does (no title, no diagram alt text, skipped heading levels; the audit of run 6): Typst
#   refused 6 of 10 documents. The accessible variant (corpus/a11y-pandoc, run 7) removes those gaps; only formulas
#   remain, as Markdown has no syntax for a formula's alt text.
# - header_footer: when a document asks for a running header in its front matter (`page:` / `header:`, the form
#   features/header-footer.md uses), every best-effort config sets the same header text and a page number through the
#   tool's documented route: Typst `set page(header:, numbering:)` in a -H include; WeasyPrint CSS @page margin boxes
#   (@top-center, @bottom-center with counter(page)); md-to-pdf pdf_options displayHeaderFooter with header and footer
#   templates (Puppeteer); Chrome the same Puppeteer options (chrome-lib.mjs). The front matter is read with shell
#   built-ins, so documents without it pay no extra process.
# Run 7 (the audit of run 6):
# - Pandoc best-effort routes draw Mermaid as SVG (mermaid-filter's documented MERMAID_FILTER_FORMAT=svg) with
#   configs/mermaid-svg.json (Mermaid's documented htmlLabels: false, so labels are SVG text, not HTML that Typst and
#   WeasyPrint cannot draw; Noto Sans). Run 6 drew them as PNG, so their labels were not text.
# - WeasyPrint best-effort typesets formulas with KaTeX ahead of time (tools/katex-filter.cjs, harness-written, the same
#   KaTeX call as the md-to-pdf route) instead of --mathml, which WeasyPrint cannot lay out.
# - The running-header text is escaped for each target (Typst string, CSS string, JavaScript and HTML).
set -eu
here=$(cd "$(dirname "$0")" && pwd)
tool=$1 config=$2 in=$3 out=$4
bin="$here/node_modules/.bin"
c="$here/configs"
hf="" n=0
while [ $n -lt 12 ] && IFS= read -r line; do
  n=$((n + 1)); case "$line" in "  header: "*) hf=${line#"  header: "} ;; esac
done < "$in"
case "$tool/$config" in
  pandoc-typst/default)
    exec pandoc "$in" -o "$out" --pdf-engine=typst --metadata-file="$c/pandoc-typst.yaml" -H "$c/typst-fonts.typ" ;;
  pandoc-typst/best-effort|pandoc-typst/best-effort-static-fonts|pandoc-typst/best-effort-ua1)
    # +alerts: Pandoc's documented GitHub-alert extension (callouts). typst-breakable.typ: Typst's documented fix
    # for tables in figures; typst-cells.typ: table.cell(breakable: false), rows kept whole (run 3). mermaid-filter (its README) with the current mermaid-cli through configs/mmdc-compat.sh;
    # --toc for the contents list, and a filter that drops the literal [TOC] request.
    # Static fonts: Typst's documented --ignore-system-fonts and --font-path (bench/fonts-static, plus symlinks to the
    # installed CJK, Math, Mono and Sans Noto files in bench/fonts-typst-sys), passed with --pdf-engine-opt.
    set --
    [ "$config" = best-effort-static-fonts ] && set -- --pdf-engine-opt=--ignore-system-fonts "--pdf-engine-opt=--font-path=$here/fonts-static:$here/fonts-typst-sys"
    # Run 7: best-effort-ua1 = best-effort plus Typst's documented PDF/UA-1 option. Typst checks the rules itself
    # and writes no PDF when the document breaks them (exit 1); run on the accessible variant (corpus/a11y-pandoc).
    [ "$config" = best-effort-ua1 ] && set -- --pdf-engine-opt=--pdf-standard=ua-1
    if [ -n "$hf" ]; then
      tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
      esc=$(printf '%s' "$hf" | sed 's/\\/\\\\/g; s/"/\\"/g')   # Typst string: backslash and quote
      printf '#set page(header: align(center, text(size: 9pt, "%s")), numbering: "1")\n' "$esc" > "$tmp/hf.typ"
      set -- "$@" -H "$tmp/hf.typ"
    fi
    MERMAID_FILTER_CMD_MMDC="$c/mmdc-compat.sh" MERMAID_FILTER_FORMAT=svg MERMAID_FILTER_MERMAID_CONFIG="$c/mermaid-svg.json" \
      pandoc -f markdown+alerts "$in" -o "$out" --pdf-engine=typst \
      --metadata-file="$c/pandoc-typst.yaml" -H "$c/typst-fonts.typ" -H "$c/typst-breakable.typ" -H "$c/typst-cells.typ" \
      --toc --lua-filter="$c/toc-marker.lua" -F "$bin/mermaid-filter" "$@" ;;
  pandoc-weasyprint/default)
    exec pandoc "$in" -o "$out" --pdf-engine=weasyprint --metadata-file="$c/pandoc-weasyprint.yaml" -c "$c/page.css" ;;
  pandoc-weasyprint/best-effort|pandoc-weasyprint/best-effort-static-fonts)
    # Run 3: the Pandoc options of the Typst best-effort route (+alerts, --toc with the [TOC] filter, mermaid-filter),
    # Pandoc's documented math route for HTML without JavaScript (--mathml), page-best.css (table rules, Noto Sans Math)
    # and weasyprint-toc.css (TOC page numbers by target-counter). Run 4: --pdf-tags. Static fonts: FONTCONFIG_FILE
    # = configs/fonts-static.conf (tools/fonts-static-conf.sh; the installed variable files of the four families rejected).
    [ "$config" = best-effort-static-fonts ] && export FONTCONFIG_FILE="$c/fonts-static.conf"
    set --
    if [ -n "$hf" ]; then
      tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
      esc=$(printf '%s' "$hf" | sed 's/\\/\\\\/g; s/"/\\"/g')   # CSS string: backslash and quote
      printf '@page { @top-center { content: "%s"; font: 9pt "Noto Sans"; } @bottom-center { content: counter(page); font: 9pt "Noto Sans"; } }\n' "$esc" > "$tmp/hf.css"
      set -- -c "$tmp/hf.css"
    fi
    MERMAID_FILTER_CMD_MMDC="$c/mmdc-compat.sh" MERMAID_FILTER_FORMAT=svg MERMAID_FILTER_MERMAID_CONFIG="$c/mermaid-svg.json" \
      pandoc -f markdown+alerts "$in" -o "$out" --pdf-engine=weasyprint \
      --metadata-file="$c/pandoc-weasyprint.yaml" -c "$c/page.css" -c "$c/page-best.css" -c "$c/weasyprint-toc.css" "$@" \
      -c "$here/node_modules/katex/dist/katex.min.css" -F "$here/tools/katex-filter.cjs" \
      --toc --lua-filter="$c/toc-marker.lua" -F "$bin/mermaid-filter" --pdf-engine-opt=--pdf-tags \
      --pdf-engine-opt=--pdf-variant=pdf/ua-2 ;;
  md-to-pdf/best-effort|md-to-pdf/best-effort-static-fonts)
    # Run 4: every option in a config file (configs/md-to-pdf-best.cjs): page setup, outline and tagged, print media
    # type, page-best.css, and Mermaid and KaTeX auto-render through its documented `script` option (the audit of run 3 finding 5).
    # Static fonts: configs/md-to-pdf-best-static.cjs (adds fonts-static-http.css).
    cfgfile="$c/md-to-pdf-best.cjs"; [ "$config" = best-effort-static-fonts ] && cfgfile="$c/md-to-pdf-best-static.cjs"
    tmp=$(mktemp -d); cp "$in" "$tmp/doc.md"
    if [ -n "$hf" ]; then
      # HTML text inside a JavaScript string: escape &, <, > for HTML, then backslash and single quote for JavaScript.
      hf=$(printf '%s' "$hf" | sed "s/&/\\&amp;/g; s/</\\&lt;/g; s/>/\\&gt;/g; s/\\\\/\\\\\\\\/g; s/'/\\\\'/g")
      printf 'const b = require("%s");\nmodule.exports = { ...b, pdf_options: { ...b.pdf_options, displayHeaderFooter: true,\n  headerTemplate: %s,\n  footerTemplate: %s } };\n' \
        "$cfgfile" "'<div style=\"font: 9pt Noto Sans; width: 100%; text-align: center\">$hf</div>'" \
        "'<div style=\"font: 9pt Noto Sans; width: 100%; text-align: center\"><span class=\"pageNumber\"></span></div>'" > "$tmp/hf.cjs"
      cfgfile="$tmp/hf.cjs"
    fi
    "$bin/md-to-pdf" --config-file "$cfgfile" "$tmp/doc.md" </dev/null >/dev/null
    mv "$tmp/doc.pdf" "$out"; rm -rf "$tmp" ;;
  md-to-pdf/default)
    # md-to-pdf writes next to its input: run on a copy in a scratch dir, then move the PDF.
    tmp=$(mktemp -d); cp "$in" "$tmp/doc.md"
    "$bin/md-to-pdf" --pdf-options '{"format":"A4","margin":"20mm"}' --stylesheet "$c/page.css" "$tmp/doc.md" </dev/null >/dev/null
    mv "$tmp/doc.pdf" "$out"; rm -rf "$tmp" ;;
  chrome-print/default|chrome-print/best-effort|chrome-print/best-effort-static-fonts)
    exec node "$here/chrome-print.mjs" "$config" "$in" "$out" ;;
  *) echo "unknown tool/config: $tool/$config" >&2; exit 2 ;;
esac
