// md-to-pdf best-effort with the static Noto instances (run 4, the audit of run 3 finding 6): the best-effort config
// plus fonts-static-http.css, whose @font-face rules load bench/fonts-static through md-to-pdf's own file server
// (basedir = bench/; Chrome blocks file:// fonts on an http page).
const path = require("path");
const base = require("./md-to-pdf-best.cjs");
module.exports = { ...base, stylesheet: [...base.stylesheet, path.join(__dirname, "fonts-static-http.css")] };
