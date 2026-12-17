#!/bin/bash
# Compila um .tex do repo: pdflatex local se existir, senão Docker (mesma imagem do CI).
# Uso: ./compile.sh _base/Patrick_Serrano_CV_2026.tex [...]
set -e
[ $# -ge 1 ] || { echo "uso: $0 arquivo.tex [...]"; exit 2; }
for f in "$@"; do
  d=$(dirname "$f"); b=$(basename "$f")
  if command -v pdflatex >/dev/null; then
    (cd "$d" && pdflatex -interaction=nonstopmode -halt-on-error "$b" >"/tmp/${b%.tex}.stdout" && pdflatex -interaction=nonstopmode -halt-on-error "$b" >"/tmp/${b%.tex}.stdout") || { grep -A3 "^!" "/tmp/${b%.tex}.stdout"; exit 1; }
  else
    docker run --rm -v "$(cd "$d" && pwd)":/workdir -w /workdir ghcr.io/xu-cheng/texlive-full pdflatex -interaction=nonstopmode -halt-on-error "$b" >/dev/null
  fi
  echo "ok: ${f%.tex}.pdf"
done
