#!/usr/bin/env python3
"""Générateur du PDF « Escalier Tiny - étude complète vN ». Usage :
  python3 gen/build.py --status                    # liste des chapitres
  python3 gen/build.py --only 1.4,4.5 -o t.pdf     # un ou plusieurs chapitres (test)
  python3 gen/build.py -o out.pdf [--sheets DIR]   # document complet (2 passes : sommaire et chapitre 7) ; planches de 4 pages
Tous les chiffres viennent de model/. Sortie : PDF + contrôle de chevauchement de texte (code retour 1 si > 0)
+ contrôle « une seule astérisque par vigilance »."""
import os, sys, json, argparse, re, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import lib
lib.plt.rcParams['figure.max_open_warning'] = 0
from lib import M, CTX
import chapters_a, chapters_b
from reg import CH
from matplotlib.backends.backend_pdf import PdfPages

def edition():
    """Numéro du PDF : VERSION.nombre de commits (+ si fichiers modifiés non commités). Sans historique Git complet : VERSION seule."""
    def git(*a):
        return subprocess.run(["git", "-C", os.path.dirname(os.path.abspath(__file__)), *a], capture_output=True, text=True, check=True).stdout.strip()
    try:
        if git("rev-parse", "--is-shallow-repository") == "true": return str(M.VERSION)
        return f"{M.VERSION}.{git('rev-list', '--count', 'HEAD')}" + ("+" if git("status", "--porcelain", "-uno") else "")
    except (OSError, subprocess.CalledProcessError):
        return str(M.VERSION)
M.VERSION = edition()             # utilisé par le nom du fichier et la couverture

def run(refs, verbose=True):
    pages, n = [], 1
    for r in refs:
        t, fn, late = CH[r]; CTX["pages"][r] = n
        ps = fn(n); pages += [(r, p) for p in ps]; n += len(ps)
    CTX["total"] = n - 1
    return pages

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--status", action="store_true"); ap.add_argument("--only"); ap.add_argument("-o", default=f"Escalier Tiny - étude complète v{lib.EDITION}.pdf")
    ap.add_argument("--sheets"); a = ap.parse_args()
    if a.status:
        for r, (t, f, late) in CH.items(): print(("FAIT  " if f else "STUB  ") + f"{r:6s} {t}" + ("  [2 passes]" if late else ""))
        return 0
    refs = a.only.split(",") if a.only else list(CH)
    if a.only and "0s" in refs:                      # sommaire de test : numéros de page du document complet
        for r_, pg_ in run([r for r in CH if CH[r][1]]): lib.plt.close(pg_.fig)
    pages = run(refs)
    if True:                                         # 2e passe : chapitres dépendant de la pagination
        for r in refs:
            if CH[r][2]:
                start = CTX["pages"][r]; new = CH[r][1](start)
                idx = [i for i, (rr, p) in enumerate(pages) if rr == r]
                assert len(idx) == len(new), f"pagination instable : chapitre {r}"
                for i, p in zip(idx, new): pages[i] = (r, p)
    bad = 0; ast = {}
    with PdfPages(a.o) as pdf:
        for i, (r, pg) in enumerate(pages, 1):
            ov = pg.overlaps(); bad += len(ov)
            if ov: print(f"chevauchement p.{i} ({r}) :", ov[:3])
            for t in pg.fig.texts:
                for m in re.findall(r"\*V\d+", t.get_text()): ast[m] = ast.get(m, 0) + 1
            pdf.savefig(pg.fig)
    if not a.only:
        miss = [f"V{i}" for i in range(1, 27) if ast.get(f"*V{i}", 0) != 1]
        print("astérisques : ", "OK (V1 à V26 une fois chacune)" if not miss else f"à corriger : {miss} {[(m, ast.get(f'*{m}', 0)) for m in miss]}")
        bad += len(miss)
    for r, pg in pages: lib.plt.close(pg.fig)
    print(f"{len(pages)} page(s) -> {a.o} ; chevauchements/erreurs : {bad}")
    return 1 if bad else 0
if __name__ == "__main__": sys.exit(main())
