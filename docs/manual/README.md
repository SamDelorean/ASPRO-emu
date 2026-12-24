# ASPRO user manual

Same structure, look and rules as the OS3K Dana manual. The chapters are Markdown;
the look is only in `style.css`. `brand/`, `fonts/`, `template.html` and `build.py` are
the same files as in OS3K Dana; `style.css` changes the footer, one label and a few table rules.

- `en/`: the English chapters. The Spanish ones have the same names and are kept outside this repository.
- `img/`: the screens. `STATUS.md`: what has to be checked.

    python3 docs/manual/build.py --final docs/manual/en ASPRO-1.0-manual-en.pdf

It needs `pandoc` and Chromium or Chrome (`CHROME` gives its path).
