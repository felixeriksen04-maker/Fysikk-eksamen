#!/bin/bash
# Bygger oppgavesett og løsningsforslag som PDF.
#
#   ./build.sh          bygger alle fem prøveeksamenene
#   ./build.sh 2 4      bygger bare eksamen 2 og 4
#
# PDF-ene havner i build/ og kopieres til ../docs/pdf/, der nettappen og README lenker til dem.
# Krever pdflatex (TeX Live med pgfplots, tcolorbox m.m.) og pdfinfo (poppler-utils).
set -u
cd "$(dirname "$0")"
mkdir -p build ../docs/pdf

nummer=("$@")
[ ${#nummer[@]} -eq 0 ] && nummer=(1 2 3 4 5)

for n in "${nummer[@]}"; do
  for job in "Proveeksamen_$n" "Proveeksamen_${n}_med_losningsforslag"; do
    pre=''
    [ "$job" != "Proveeksamen_$n" ] && pre='\def\medlf{}'
    for runde in 1 2; do
      pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname="$job" \
        "${pre}\input{eksamen$n.tex}" > "build/$job.out" 2>&1 \
        || { echo "FEIL i $job:"; grep -A8 '^!' "build/$job.log" | head -30; exit 1; }
    done
    echo "== $job: $(pdfinfo "build/$job.pdf" | grep Pages)"
    grep -E "^(Overfull|LaTeX Warning: (Reference|Label))" "build/$job.log" | head
    cp "build/$job.pdf" ../docs/pdf/
  done
done
