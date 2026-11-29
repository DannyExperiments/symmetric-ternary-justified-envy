# Manuscript build

With AMS-LaTeX and latexmk available, run from this directory:

    latexmk -pdf -halt-on-error main.tex

For a local Tectonic 0.17 build with the TeX bundle already available:

    SOURCE_DATE_EPOCH=1795910400 tectonic -X compile --only-cached --bundle "$TEX_BUNDLE" main.tex

The bibliography is [references.bib](references.bib). See the [PDF receipt](../receipts/pdf-build.txt).
