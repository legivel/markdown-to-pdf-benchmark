#!/bin/sh
# Writes a fontconfig file for cold runs: Homebrew's fonts.conf with every <cachedir> replaced by one empty
# directory, so fontconfig (WeasyPrint) cannot use any cache built earlier. Usage: cold-fonts-conf.sh <cache-dir> <out.conf>
set -eu
conf=$(brew --prefix)/etc/fonts/fonts.conf
sed -e "s#<include ignore_missing=\"yes\">conf.d</include>#<include ignore_missing=\"yes\">$(dirname "$conf")/conf.d</include>#" \
    -e '/<cachedir/d' -e "s#</fontconfig>#<cachedir>$1/fontconfig</cachedir></fontconfig>#" "$conf" > "$2"
