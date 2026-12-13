#!/usr/bin/env python3
"""Générateur du PDF « Escalier Tiny - étude complète vN ». Usage :
  python3 gen/build.py --status                 # chapitres implémentés / à écrire
  python3 gen/build.py --only 1.4,1.5 -o t.pdf   # un ou plusieurs chapitres (test)
  python3 gen/build.py -o out.pdf                # tout ce qui est implémenté
Tous les chiffres viennent de model/model.py et model/vigilances.json. Sortie : PDF + contrôle de chevauchement
(code retour 1 si un texte en recouvre un autre). Les chapitres STUB ne produisent rien : ils sont listés."""
import os, sys, json, argparse
sys.path.insert(0, os.path.dirname(__file__))
import lib
from lib import Page, M
from matplotlib.backends.backend_pdf import PdfPages

CH = {}   # réf -> (titre, fonction | None)
def chap(ref, titre, impl=True):
    def d(f): CH[ref] = (titre, f if impl else None); return f
    return d
def stub(ref, titre): CH[ref] = (titre, None)

# ---------- chapitres implémentés ----------
def vue_page(ref, vue, titre, n, ossature=False):
    pg = Page(titre, ref, n); a = pg.ax()
    lib.draw_vue(pg, a, vue, ossature=ossature)
    xs = {"SUD": (1, 0), "NORD": (-1, 0), "EST": (-1, 0)}
    if vue in ("SUD", "NORD"):
        pg.triad(a, (-60 if vue == "SUD" else 40, -30 + 40), [(1 if vue == "SUD" else -1, 0, "X" if vue == "SUD" else "-X"), (0, 1, "Z")], 250)
    else:
        pg.triad(a, (900, 100), [(-1, 0, "-Y"), (0, 1, "Z")], 250)
    pg.text(a, 0.5, 0.995, lib.VUES[vue]["title"], transform=a.transAxes, ha="center", fontsize=8)
    return pg

@chap("1.4", "Vue SUD")
def c14(n): return [vue_page("1.4", "SUD", "Vue SUD — depuis le salon", n)]
@chap("1.5", "Vue EST")
def c15(n): return [vue_page("1.5", "EST", "Vue EST — depuis l'est", n)]
@chap("1.6", "Vue NORD")
def c16(n): return [vue_page("1.6", "NORD", "Vue NORD — mur à droite", n)]
@chap("1.7", "Vue de DESSUS")
def c17(n):
    pg = Page("Vue de DESSUS — mezzanine en haut, salon en bas", "1.7", n); a = pg.ax()
    lib.draw_dessus(pg, a)
    pg.triad(a, (-60, -1000), [(1, 0, "X"), (0, 1, "-Y")], 250)
    return [pg]
@chap("2.1", "Élévation de l'ossature")
def c21(n): return [vue_page("2.1", "EST", "Élévation de l'ossature du mur gauche (plan Y-Z, vue EST)", n, ossature=True)]

@chap("4.5", "Tableau des éléments")
def c45(n):
    rows = [[k, p.grp, p.desc[:46], f"{p.box[0]:g}–{p.box[1]:g}", f"{p.box[2]:g}–{p.box[3]:g}", f"{p.box[4]:g}–{p.box[5]:g}", p.mat]
            for k, p in M.PIECES.items()]
    out = []
    for i in range(0, len(rows), 17):
        pg = Page(f"Tableau des éléments ({i // 17 + 1}/{-(-len(rows) // 17)})", "4.5", n + len(out)); a = pg.ax(equal=False)
        lib.table(pg, a, ["ID", "Groupe", "Désignation", "X", "Y", "Z", "Matériau"], rows[i:i + 17], [.07, .07, .36, .10, .12, .12, .16])
        out.append(pg)
    return out

@chap("7", "Vigilances V1 à V26")
def c7(n):
    V = json.load(open(os.path.join(os.path.dirname(__file__), "..", "model", "vigilances.json"), encoding="utf-8"))
    rows = [[v["code"], v["titre"][:88], v["statut"]] for v in V]
    out = []
    for i in range(0, len(rows), 17):
        pg = Page(f"Points de vigilance ({i // 17 + 1}/{-(-len(rows) // 17)})", "7", n + len(out)); a = pg.ax(equal=False)
        lib.table(pg, a, ["Réf.", "Sujet", "Statut"], rows[i:i + 17], [.07, .81, .12]); out.append(pg)
    return out

# ---------- chapitres à écrire (STUB) ----------
for r, t in [("0", "Couverture (perspective SE réaliste, seule page en couleur) / sommaire"), ("1.1", "Fiche de l'ouvrage"),
             ("1.2", "Perspective SE"), ("1.3", "Perspective NE"), ("2.2", "Nez oblique Π"),
             ("3", "Fixation : coupes A-A, B-B, C-C, D-D, E-E"), ("4.1-4.4,4.6,4.7", "Éléments : fiches et meuble cuisine"),
             ("5", "Débit et calepinage (Twin Okoumé 3100×1530 ; 2500×1220 ; tasseaux 2400)"), ("6", "Mise en œuvre (phases 0 à 6)"),
             ("A", "Annexes"), ("*Vn", "astérisques de vigilance uniques (pagination en deux passes)")]:
    stub(r, t)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--status", action="store_true"); ap.add_argument("--only")
    ap.add_argument("-o", default="sortie.pdf"); a = ap.parse_args()
    if a.status:
        for r, (t, f) in CH.items(): print(("FAIT  " if f else "STUB  ") + f"{r:16s} {t}")
        return 0
    refs = a.only.split(",") if a.only else [r for r, (t, f) in CH.items() if f]
    n, bad, pages = 1, 0, 0
    with PdfPages(a.o) as pdf:
        for r in refs:
            for pg in CH[r][1](n):
                ov = pg.overlaps(); bad += len(ov); pages += 1; n += 1
                if ov: print(f"chevauchement p.{n - 1} ({r}) :", ov[:4])
                pdf.savefig(pg.fig); lib.plt.close(pg.fig)
    print(f"{pages} page(s) -> {a.o} ; chevauchements : {bad}")
    return 1 if bad else 0
if __name__ == "__main__": sys.exit(main())
