"""Bibliothèque de dessin A4 paysage : cadre, vues orthogonales, étiquettes, tableaux, contrôle de chevauchement.
Toutes les cotes viennent de model/model.py. Aucune cote n'est écrite ici."""
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "model"))
import model as M

W, H = 11.69, 8.27
GOLD, ORANGE, BLEU, PALE, ALT = "#b8964a", "#f28c28", "#9ed9ea", "#fbf8ec", "#efefec"
FOOT = "Escalier Tiny - dossier de passation - plan A850 - cotes en mm"
DRAW = (0.04, 0.13, 0.92, 0.77)          # x, y, w, h (fraction) ; bas 0.13 : en dessous = encadrés

class Page:
    def __init__(self, titre, ref, n):
        self.fig = plt.figure(figsize=(W, H)); self.texts = []; self.titre = titre
        f = self.fig
        f.patches.append(Rectangle((0, 0.935), 1, 0.065, transform=f.transFigure, fc="black", ec="none"))
        f.patches.append(Rectangle((0, 0.932), 1, 0.003, transform=f.transFigure, fc=GOLD, ec="none"))
        f.text(0.03, 0.967, f"{ref}  {titre}", color="white", fontsize=12, va="center", weight="bold")
        f.text(0.03, 0.02, FOOT, fontsize=7, color="#555")
        f.text(0.97, 0.02, str(n), fontsize=8, ha="right", color="#555")

    def ax(self, rect=DRAW, equal=True):
        a = self.fig.add_axes(rect)
        if equal: a.set_aspect("equal", adjustable="box")
        a.axis("off"); return a

    def text(self, a, x, y, s, **k):
        t = a.text(x, y, s, **k); self.texts.append(t); return t

    def label(self, a, s, target, pos, fs=7):
        """texte au bout d'une flèche fine, fond clair ; identifiants jamais encadrés"""
        t = a.annotate(s, xy=target, xytext=pos, fontsize=fs, ha="center", va="center", zorder=9,
                       bbox=dict(fc=PALE, ec="none", pad=1.2),
                       arrowprops=dict(arrowstyle="-", lw=0.5, color="#444"))
        self.texts.append(t); return t

    def triad(self, a, origin, labels, L):
        """axes X/Y/Z de la vue : labels = ((dx,dy,'X'),(dx,dy,'Z'))"""
        ox, oy = origin
        for dx, dy, n in labels:
            a.annotate("", xy=(ox + dx * L, oy + dy * L), xytext=(ox, oy), arrowprops=dict(arrowstyle="->", lw=0.9))
            self.texts.append(a.text(ox + dx * L * 1.18, oy + dy * L * 1.18, n, fontsize=8, ha="center", va="center", weight="bold"))

    def overlaps(self):
        self.fig.canvas.draw(); r = self.fig.canvas.get_renderer()
        bb = [(t.get_text(), t.get_window_extent(r)) for t in self.texts if t.get_text()]
        bad = [(a[0], b[0]) for i, a in enumerate(bb) for b in bb[i + 1:] if a[1].overlaps(b[1])]
        return bad

# ---- vues orthogonales -------------------------------------------------------------------------------
VUES = {  # nom: (h(x,y), ordre de tracé far->near sur la clé, libellé de l'axe horizontal)
 "SUD":    dict(h=lambda x, y: x,  key=lambda b: b[3], title="vue SUD (depuis le salon, X vers la droite)"),
 "EST":    dict(h=lambda x, y: -y, key=lambda b: b[0], title="vue EST (depuis l'est, salon à gauche, mezzanine à droite)"),
 "NORD":   dict(h=lambda x, y: -x, key=lambda b: -b[2], title="vue NORD (mur à droite)"),
}

def box_rect(vue, b):
    """rectangle (h0, h1, z0, z1) d'une boîte dans une vue SUD/EST/NORD"""
    x0, x1, y0, y1, z0, z1 = b
    h = VUES[vue]["h"]
    if vue == "SUD":  return x0, x1, z0, z1
    if vue == "NORD": return -x1, -x0, z0, z1
    return -y1, -y0, z0, z1                                # EST

def mezzanine_rect(vue):
    P = M.MEZZANINE
    if vue in ("SUD", "NORD"):
        h0, h1 = (0, 2300) if vue == "SUD" else (-2300, 0)
        return [(h0, h1, *P["plancher_z"]), (h0, h1, P["S1_z"][0], P["S1_z"][1])]
    return [(-310, 920, *P["plancher_z"])]

def style(grp):
    fc, hatch = M.GROUPES[grp]; return fc, hatch

def draw_vue(pg, a, vue, pieces=None, ossature=False):
    """trace la vue ; retourne les limites (h, z)"""
    pcs = {k: p for k, p in M.PIECES.items() if pieces is None or k in pieces}
    for h0, h1, z0, z1 in mezzanine_rect(vue):
        a.add_patch(Rectangle((h0, z0), h1 - h0, z1 - z0, fc="#cfcfcf", ec="#555", lw=0.4, hatch="\\\\", zorder=1))
    for i, (k, p) in enumerate(sorted(pcs.items(), key=lambda kv: VUES[vue]["key"](kv[1].box))):
        h0, h1, z0, z1 = box_rect(vue, p.box); fc, hatch = style(p.grp)
        a.add_patch(Rectangle((h0, z0), h1 - h0, z1 - z0, fc=fc, ec="#222", lw=0.3, hatch=hatch or None, zorder=2 + i * 1e-3))
    if ossature and vue == "EST":
        for k, (d, y0, y1, z0, z1, sec, role) in M.OSSATURE.items():
            a.add_patch(Rectangle((-y1, z0), y1 - y0, z1 - z0, fc=ORANGE, ec="#a55a00", lw=0.3, alpha=0.9, zorder=1.5))
        for k, (y0, y1, z0, z1) in M.FENETRES.items():
            a.add_patch(Rectangle((-y1, z0), y1 - y0, z1 - z0, fc=BLEU, ec="#3b8aa3", lw=0.6, zorder=1.6))
    a.plot([min(0, -920), 1000], [0, 0], color="k", lw=0.8)                         # plancher fini Z=0
    if vue == "SUD":  a.set_xlim(-100, 2400); a.set_ylim(-60, 2850)
    if vue == "NORD": a.set_xlim(-2400, 100); a.set_ylim(-60, 2850)
    if vue == "EST":  a.set_xlim(-1100, 1000 + 100); a.set_ylim(-60, 2850)
    return a

def draw_dessus(pg, a):
    P = M.MEZZANINE
    a.add_patch(Polygon([(x, -y) for x, y in P["plancher_poly"]], fc="#cfcfcf", ec="#555", lw=0.4, hatch="\\\\", zorder=1))
    items = sorted(M.PIECES.items(), key=lambda kv: kv[1].box[5])
    for i, (k, p) in enumerate(items):
        x0, x1, y0, y1, z0, z1 = p.box; fc, hatch = style(p.grp)
        if k in M.OBLIQUES:
            o = M.OBLIQUES[k]; lo = o[1]
            if o[0] == "const": poly = [(x0, M.pi(x0, lo)), (x1, M.pi(x1, lo)), (x1, y1), (x0, y1)]
            else: hi = o[2]; poly = [(x0, M.pi(x0, lo)), (x1, M.pi(x1, lo)), (x1, M.pi(x1, hi)), (x0, M.pi(x0, hi))]
            a.add_patch(Polygon([(x, -y) for x, y in poly], fc=fc, ec="#222", lw=0.3, hatch=hatch or None, zorder=2 + i * 1e-3))
        else:
            a.add_patch(Rectangle((x0, -y1), x1 - x0, y1 - y0, fc=fc, ec="#222", lw=0.3, hatch=hatch or None, zorder=2 + i * 1e-3))
    a.set_xlim(-100, 2400); a.set_ylim(-1100, 1000)
    return a

# ---- tableaux --------------------------------------------------------------------------------------------
def table(pg, a, cols, rows, widths, y0=0.97, rh=0.052, fs=7.5):
    """cols : titres ; rows : listes de str ; widths : fractions de l'axe (somme 1). Axe en coordonnées 0-1."""
    a.set_xlim(0, 1); a.set_ylim(0, 1); a.axis("off")
    xs = [sum(widths[:i]) for i in range(len(widths))]
    a.add_patch(Rectangle((0, y0 - rh), 1, rh, fc="#222", ec="none"))
    for x, c in zip(xs, cols): pg.text(a, x + 0.004, y0 - rh / 2, c, color="white", fontsize=fs, va="center", weight="bold")
    for i, r in enumerate(rows):
        y = y0 - rh * (i + 2)
        if i % 2 == 0: a.add_patch(Rectangle((0, y), 1, rh, fc=ALT, ec="none"))
        for x, w, c in zip(xs, widths, r):
            pg.text(a, x + 0.004, y + rh / 2, str(c), fontsize=fs, va="center", clip_on=True)
