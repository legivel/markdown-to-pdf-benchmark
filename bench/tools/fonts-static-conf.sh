#!/bin/sh
# Run 4 (the audit of run 3 finding 6): fontconfig file for Pandoc + WeasyPrint with the static Noto
# instances of bench/fonts-static. Homebrew's fonts.conf (every system font directory) plus bench/fonts-static, and the
# installed variable files of the same four families rejected, so fontconfig can only pick the static instances.
# Nothing is installed: WeasyPrint reads it through FONTCONFIG_FILE (convert.sh). Usage: fonts-static-conf.sh <out.conf>
set -eu
here=$(cd "$(dirname "$0")/.." && pwd)
conf=$(brew --prefix)/etc/fonts/fonts.conf
{
  echo '<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd"><fontconfig>'
  echo "  <include ignore_missing=\"no\">$conf</include>"
  echo "  <dir>$here/fonts-static</dir>"
  echo '  <selectfont><rejectfont>'
  for f in 'NotoSerif[*' 'NotoSerif-Italic[*' 'NotoSansDevanagari[*' 'NotoNaskhArabic[*' 'NotoSansArabic[*'; do
    echo "    <glob>*/$f</glob>"
  done
  echo '  </rejectfont></selectfont>'
  echo '</fontconfig>'
} > "$1"
