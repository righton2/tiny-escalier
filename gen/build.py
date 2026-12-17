#!/usr/bin/env python3
"""Générateur des 4 documents « Escalier Tiny » (gen/reg.py : VOLS). Usage :
  python3 gen/build.py --status                    # documents et chapitres
  python3 gen/build.py --only 1.4,4.5 -o t.pdf     # un ou plusieurs chapitres (test)
  python3 gen/build.py [--doc A,C] [-d DIR]        # les 4 PDF (ou certains) ; 2 passes : renvois, sommaires, chapitre 7
Tous les chiffres viennent de model/. Sortie : PDF + contrôle de chevauchement de texte (code retour 1 si > 0)
+ contrôle « une seule astérisque par vigilance » sur l'ensemble des 4."""
import os, sys, json, argparse, re, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import lib
lib.plt.rcParams['figure.max_open_warning'] = 0
from lib import M, CTX
import chapters_a, chapters_b
from reg import CH, VOLS, LIMINAIRES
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

def run(plan):
    """plan = [(document, [chapitres])]. Pages numérotées en continu en interne ; lib.lieu() donne la page du document."""
    pages, n = [], 1
    for v, refs in plan:
        CTX["vol"] = v
        if v: CTX["debuts"][v] = n
        for r in refs:
            fn = CH[r][1]
            if not fn: continue
            CTX["pages"][r] = n; ps = fn(n); pages += [(v, r, n + k, p) for k, p in enumerate(ps)]; n += len(ps)
    CTX["total"] = n - 1
    return pages

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--status", action="store_true"); ap.add_argument("--only"); ap.add_argument("-o", default="test.pdf")
    ap.add_argument("--doc", help="documents à écrire (ex. A,C) ; défaut : les quatre"); ap.add_argument("-d", default=".", help="dossier de sortie"); a = ap.parse_args()
    CTX["noms"] = {v: nom for v, (nom, _) in VOLS.items()}
    dans = [r for _, l in VOLS.values() for r in l.split(",") if r not in LIMINAIRES]
    assert sorted(dans) == sorted(r for r in CH if r not in LIMINAIRES), "chaque chapitre doit être dans un seul document"
    if a.status:
        for v, (nom, l) in VOLS.items():
            print(f"--- {v} {nom}")
            for r in l.split(","):
                t, f, late = CH[r]; print(("FAIT  " if f else "STUB  ") + f"{r:6s} {t}" + ("  [2 passes]" if late else ""))
        return 0
    plan = [("", a.only.split(","))] if a.only else [(v, l.split(",")) for v, (_, l) in VOLS.items()]
    pages = run(plan)                                # les quatre sont toujours construits : renvois entre documents
    debut = {(v, r): g for v, r, g, _ in reversed(pages)}
    for (v, r), g in debut.items():                  # 2e passe : chapitres dépendant de la pagination
        if not CH[r][2]: continue
        CTX["vol"] = v
        for (v2, r2), g2 in debut.items():
            if v2 == v: CTX["pages"][r2] = g2
        idx = [i for i, p in enumerate(pages) if p[:2] == (v, r)]; new = CH[r][1](g)
        assert len(idx) == len(new), f"pagination instable : chapitre {r}"
        for i, p in zip(idx, new): lib.plt.close(pages[i][3].fig); pages[i] = (v, r, pages[i][2], p)
    bad = 0; ast = {}
    for v, _ in plan:
        lot = [p for p in pages if p[0] == v]
        sortie = a.o if a.only else os.path.join(a.d, f"Escalier Tiny - {v} {CTX['noms'][v]} v{lib.EDITION}.pdf")
        ecrire = a.only or not a.doc or v in a.doc.split(",")
        with PdfPages(sortie if ecrire else os.devnull) as pdf:
            for _, r, g, pg in lot:
                ov = pg.overlaps(); bad += len(ov)
                if ov: print(f"chevauchement {v} p.{lib.lieu(g)[1]} ({r}) :", ov[:3])
                for t in pg.fig.texts:
                    for m in re.findall(r"\*V\d+", t.get_text()): ast[m] = ast.get(m, 0) + 1
                if ecrire: pdf.savefig(pg.fig)
        if ecrire: print(f"{len(lot)} page(s) -> {sortie}")
    if not a.only:
        miss = [f"V{i}" for i in range(1, 27) if ast.get(f"*V{i}", 0) != 1]
        print("astérisques : ", "OK (V1 à V26 une fois chacune)" if not miss else f"à corriger : {miss} {[(m, ast.get(f'*{m}', 0)) for m in miss]}")
        bad += len(miss)
    for p in pages: lib.plt.close(p[3].fig)
    print(f"{len(pages)} page(s) au total ; chevauchements/erreurs : {bad}")
    return 1 if bad else 0
if __name__ == "__main__": sys.exit(main())
