"""Bibliothèque de dessin A4 paysage : cadre, vues orthogonales, étiquettes, tableaux, contrôle de chevauchement.
Toutes les cotes viennent de model/model.py. Aucune cote n'est écrite ici."""
import os, sys, re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
from matplotlib.transforms import Bbox
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "model"))
import model as M

W, H = 11.69, 8.27
GOLD, ORANGE, BLEU, PALE, ALT = "#b8964a", "#f28c28", "#9ed9ea", "#fbf8ec", "#efefec"
def _edition():
    """« 14.38 » = VERSION du modèle + nombre de commits depuis le dernier changement de VERSION. Sans historique Git : « 14 »."""
    import subprocess
    git = lambda *a: subprocess.check_output(["git", "-C", os.path.dirname(os.path.abspath(__file__)), *a], text=True, stderr=subprocess.DEVNULL).strip()
    try:
        if git("rev-parse", "--is-shallow-repository") == "true": return str(M.VERSION)
        base = git("log", "-G", "^VERSION *=", "-n1", "--format=%H", "--", ":/model/model.py")
        return f"{M.VERSION}.{git('rev-list', '--count', base + '..HEAD')}" if base else str(M.VERSION)
    except (OSError, subprocess.CalledProcessError): return str(M.VERSION)
EDITION = _edition()
def pied():
    v = CTX["vol"]; doc = f"{v} {CTX['noms'][v]} - " if v else ""
    return f"Escalier Tiny - {doc}v{EDITION} - plan A850 - cotes en mm"
def lieu(g):
    """page globale -> (document, page dans ce document) ; ("", g) hors découpage (--only)"""
    d = [(deb, v) for v, deb in CTX["debuts"].items() if deb <= g]
    if not d: return "", g
    deb, v = max(d); return v, g - deb + 1
def folio(g, depuis):
    """renvoi vers la page g écrit sur la page « depuis » : « p.4 » dans le même document, sinon « B p.4 »"""
    v, p = lieu(g)
    return f"p.{p}" if v == lieu(depuis)[0] else f"{v} p.{p}"
DRAW = (0.04, 0.13, 0.92, 0.77)          # x, y, w, h (fraction) ; bas 0.13 : en dessous = encadrés

def mm(v):
    """mesure suivie de mm, collé : mm(2030) -> '2030mm' (charte, lot A)"""
    return f"{v:g}mm"

def mm_rng(a, b):
    return f"{a:g}–{b:g}mm"

_N = r"−?\d+(?:,\d+)?"
_R = rf"{_N}(?:(?:\s?[–→]\s?|\sà\s){_N})?"
_L = rf"{_R}(?:(?:,\s|\set\s){_R})*"
_AXE = re.compile(rf"\b([XYZ]) (≈ )?({_L})(?!mm|\d|,\d|\s?[–→]|(?:,\s|\sà\s|\set\s)−?\d)")
_ITEM = re.compile(rf"({_R})(?!mm|\d|,\d)")
_JEU = re.compile(r"\b(jeu \d+(?:,\d+)?)(?!mm|\d|,\d)")
_EN = re.compile(r"(\d+(?:,\d+)?)( en [YZ]\b)")
_PI3 = re.compile(r"Π\s?\+\s?(\d+)")
def u(s):
    """charte (lot A) : « mm » collé après les mesures d'un texte : « Y 500, 600 » -> « Y 500mm, 600mm » ;
    « jeu 3 » -> « jeu 3mm » ; « 35 en Y » -> « 35mm en Y ». Sans effet sur un texte qui a déjà ses unités."""
    s = s.replace("coupées au nez (Π+3)", "coupées au nez oblique + 3mm")           # lot D : « Π » n'apparaît plus dans le PDF
    s = _PI3.sub(lambda m: f"nez oblique + {m.group(1)}mm", s).replace("Π", "nez oblique")
    s = _AXE.sub(lambda m: f"{m.group(1)} {m.group(2) or ''}" + _ITEM.sub(lambda k: k.group(1) + "mm", m.group(3)), s)
    s = _JEU.sub(lambda m: m.group(1) + "mm", s)
    return _EN.sub(lambda m: m.group(1) + "mm" + m.group(2), s)

# mise en page des plans (lot B) : schéma à gauche, légende encadrée à droite
PLAN = (0.045, 0.13, 0.66, 0.75)
LEG = (0.725, 0.13, 0.265, 0.76)

def marge(rect, span, cols=2, inch=0.6):
    """marge (mm de données) à réserver de chaque côté d'un schéma pour les colonnes d'étiquettes (≈ inch pouces)
    rect = rectangle du schéma (fraction de page) ; span = (largeur, hauteur) du tracé en mm"""
    w, h = rect[2] * W, rect[3] * H
    return round(max(inch * span[0] / max(w - cols * inch, 0.5), inch * span[1] / h))

def cut_rect(mode, b):
    """rectangle (h0, h1, v0, v1) d'une boîte dans une coupe : 'Y' (h = X), 'YN' (h = −X), 'X' (h = −Y), 'Z' (h = X, v = −Y)"""
    if mode == "Y": return b[0], b[1], b[4], b[5]
    if mode == "YN": return -b[1], -b[0], b[4], b[5]
    if mode == "X": return -b[3], -b[2], b[4], b[5]
    return b[0], b[1], -b[3], -b[2]

class Page:
    def __init__(self, titre, ref, n, sub=""):
        self.fig = plt.figure(figsize=(W, H)); self.texts = []; self.titre = titre
        f = self.fig
        f.patches.append(Rectangle((0, 0.935), 1, 0.065, transform=f.transFigure, fc="black", ec="none"))
        f.patches.append(Rectangle((0, 0.932), 1, 0.003, transform=f.transFigure, fc=GOLD, ec="none"))
        t0 = f.text(0.03, 0.967, f"{ref}  {titre}", color="white", fontsize=12, va="center", weight="bold")
        if sub:                                   # sous-titre : dans le bandeau noir, en bas à droite (charte, lot A)
            self.texts += [t0, f.text(0.97, 0.9445, sub, color="#d9c98f", fontsize=7.5, ha="right", va="center")]
        f.text(0.03, 0.02, pied(), fontsize=7, color="#555")
        f.text(0.97, 0.02, str(lieu(n)[1]), fontsize=8, ha="right", color="#555")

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

    def triad(self, a, origin, labels, L, cote="droite"):
        """repère des axes du schéma a, posé contre ce schéma (côté 'droite' ou 'gauche', vers le bas).
        labels = [(dx, dy, nom)] ; origin et L : ignorés. Placement fait en fin de page (poser_reperes)."""
        if not hasattr(self, "reperes"): self.reperes = []
        self.reperes.append((a, labels, cote))

    def poser_reperes(self):
        reperes, self.reperes = getattr(self, "reperes", []), []
        if not reperes: return
        self.fig.canvas.draw(); r = self.fig.canvas.get_renderer(); inv = self.fig.transFigure.inverted()
        fig = lambda bb: bb.transformed(inv)
        w, h = 0.52 / W, 0.52 / H
        for a, labels, cote in reperes:
            for essai in range(5):
                if a.axison:
                    tb = fig(a.get_tightbbox(r)); propre = [tb]
                else:                                   # perspective : élément par élément, les coins vides sont utilisables
                    cadre = a.get_window_extent(r)
                    bbs = [Bbox.intersection(o.get_window_extent(r), cadre) for o in list(a.patches) + list(a.lines) + list(a.texts)]
                    propre = [fig(b) for b in bbs if b is not None]; tb = Bbox.union(propre)
                autres = [fig(o.get_tightbbox(r)) for o in self.fig.axes if o is not a] + [fig(t.get_window_extent(r)) for t in self.fig.texts]
                obst = propre + autres
                cx, cy = (tb.x1 if cote == "droite" else tb.x0), max(tb.y0, 0.09)
                def cout(p):
                    dx, dy = (p[0] + w / 2 - cx) * W, (p[1] + h / 2 - cy) * H
                    return dx * dx + (dy * (1.6 if dy > 0.3 else 1.0)) ** 2
                cands = [(i * 0.004, 0.086 + j * 0.006) for i in range(int((0.998 - w) / 0.004) + 1) for j in range(int((0.915 - h - 0.086) / 0.006))]
                mid = (tb.x0 + tb.x1) / 2
                cands = [p for p in cands if (p[0] + w / 2 > mid) == (cote == "droite")]
                for x, y in sorted(cands, key=cout):
                    b = Bbox.from_bounds(x, y, w, h)
                    if not any(b.overlaps(o) for o in obst): break
                else:                               # pas de place : on resserre le schéma de ce côté
                    p = a.get_position(original=True); d = w + 0.008
                    a.set_position([p.x0 + (d if cote == "gauche" else 0), p.y0, p.width - d, p.height]); self.fig.canvas.draw()
                    continue
                self._repere((x, y, w, h), labels); break
            else:
                raise RuntimeError(f"pas de place pour le repère : {self.titre}")

    def _repere(self, pos, labels):
        t = self.fig.add_axes(pos); t.set_aspect("equal", adjustable="box"); t.axis("off"); t.set_xlim(-1.5, 1.5); t.set_ylim(-1.5, 1.5)
        xs = [0] + [d[0] for d in labels]; ys = [0] + [d[1] for d in labels]
        ox, oy = -(min(xs) + max(xs)) / 2, -(min(ys) + max(ys)) / 2
        for dx, dy, n in labels:
            t.annotate("", xy=(ox + dx, oy + dy), xytext=(ox, oy), arrowprops=dict(arrowstyle="->", lw=0.9, shrinkA=0, shrinkB=0))
            self.texts.append(t.text(ox + dx * 1.35, oy + dy * 1.35, n, fontsize=7.5, ha="center", va="center", weight="bold"))

    def overlaps(self):
        self.poser_reperes(); self.fig.canvas.draw(); r = self.fig.canvas.get_renderer()
        bb = [(t.get_text(), t.get_window_extent(r)) for t in self.texts if t.get_text()]
        bad = [(a[0], b[0]) for i, a in enumerate(bb) for b in bb[i + 1:] if a[1].overlaps(b[1])]
        W_, H_ = self.fig.canvas.get_width_height()
        notes = any(t.get_text() in NOTE_COL for t in self.fig.texts)
        ast = [t.get_window_extent(r) for t in self.fig.texts if t.get_text().startswith("*V")]
        for a in self.fig.axes:
            if notes and a.axison:
                for t in [a.xaxis.label] + a.get_xticklabels():
                    if t.get_text() and t.get_window_extent(r).y0 < 0.084 * H_: bad.append(("encadré", t.get_text()))
            for p in a.patches:
                if ast and p.get_facecolor()[:3] == (34/255,) * 3 and any(p.get_window_extent(r).overlaps(b) for b in ast): bad.append(("astérisque", "en-tête"))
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
    ye = max(y for _, y in P["S1_poly"]); yo = min(y for _, y in P["S1_poly"])       # vue EST : y de -920 au nez côté est
    return [(-ye, -min(y for _, y in P["plancher_poly"]), *P["plancher_z"]), (-ye, -yo, *P["S1_z"])]

def visible(vue, k, keys=None):
    """point (h, v) de la pièce k que rien de plus proche ne masque dans la vue, sinon None"""
    def rv(b):
        if vue == "DESSUS": return (b[0], b[1], -b[3], -b[2]), b[5]
        return box_rect(vue, b), {"SUD": b[3], "EST": b[1], "NORD": -b[2]}[vue]
    (h0, h1, v0, v1), pres = rv(M.PIECES[k].box)
    autres = [rv(M.PIECES[j].box) for j in (keys or M.PIECES) if j != k]
    f = (0.5, 0.3, 0.7, 0.12, 0.88)
    for p in ((h0 + (h1 - h0) * i, v0 + (v1 - v0) * j) for i in f for j in f):
        if not any(d > pres and r[0] < p[0] < r[1] and r[2] < p[1] < r[3] for r, d in autres): return p
    return None

def style(grp):
    fc, hatch = M.GROUPES[grp]; return fc, hatch

def draw_vue(pg, a, vue, pieces=None, ossature=False):
    """trace la vue ; retourne les limites (h, z)"""
    pcs = {k: p for k, p in M.PIECES.items() if pieces is None or k in pieces}
    for h0, h1, z0, z1 in mezzanine_rect(vue):
        a.add_patch(Rectangle((h0, z0), h1 - h0, z1 - z0, fc="#cfcfcf", ec="#555", lw=0.4, hatch="\\\\", zorder=1 if vue == "SUD" else 4, alpha=1 if vue == "SUD" else 0.8))
    for i, (k, p) in enumerate(sorted(pcs.items(), key=lambda kv: VUES[vue]["key"](kv[1].box))):
        h0, h1, z0, z1 = box_rect(vue, p.box); fc, hatch = style(p.grp)
        a.add_patch(Rectangle((h0, z0), h1 - h0, z1 - z0, fc=fc, ec="#222", lw=0.3, hatch=hatch or None, zorder=2 + i * 1e-3))
    if ossature and vue == "EST":
        for k, (d, y0, y1, z0, z1, sec, role) in M.OSSATURE.items():
            a.add_patch(Rectangle((-y1, z0), y1 - y0, z1 - z0, fc=ORANGE, ec="#a55a00", lw=0.3, alpha=0.5, zorder=1.5))
        for k, (y0, y1, z0, z1) in M.FENETRES.items():
            a.add_patch(Rectangle((-y1, z0), y1 - y0, z1 - z0, fc=BLEU, ec="#3b8aa3", lw=0.6, zorder=1.6))
    a.plot([min(0, -920), 1000], [0, 0], color="k", lw=0.8)                         # plancher fini Z=0
    if vue == "SUD":  a.set_xlim(-100, 2400); a.set_ylim(-60, 2850)
    if vue == "NORD": a.set_xlim(-2400, 100); a.set_ylim(-60, 2850)
    if vue == "EST":  a.set_xlim(-1100, 1000 + 100); a.set_ylim(-60, 2850)
    return a

def draw_dessus(pg, a):
    P = M.MEZZANINE
    a.add_patch(Polygon([(x, -y) for x, y in P["plancher_poly"]], fc="none", ec="#777", lw=0.5, hatch="\\\\", zorder=5))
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

# ---- ajouts : graduations, cotes, encadrés, astérisques, coupes --------------------------------------------
NOTE_COL = {"CONSEIL": "#4f9d5d", "INFO": "#3b78b0", "NE PAS OUBLIER": "#d9b500", "ATTENTION": "#c0504d"}
CTX = {"pages": {}, "total": 0, "elem": {}, "vu": {}, "vol": "", "noms": {}, "debuts": {}}   # 1re passe : réf -> page ; ID -> page du tableau ; ID -> pages des plans

def ticks(a, xt, yt, xl="", yl="", xfmt=None, yfmt=None):
    a.axis("on")
    for s in a.spines.values(): s.set_visible(False)
    a.set_xticks(xt); a.set_yticks(yt)
    if xfmt: a.set_xticklabels([xfmt(v) for v in xt])
    if yfmt: a.set_yticklabels([yfmt(v) for v in yt])
    a.tick_params(labelsize=5.5, length=2, color="#888", labelcolor="#555")
    a.grid(True, color="#777", alpha=0.45, lw=0.5, ls=(0, (4, 3))); a.set_axisbelow(False)
    a.spines["bottom"].set_visible(True); a.spines["left"].set_visible(True)
    a.spines["bottom"].set_color("#888"); a.spines["left"].set_color("#888")
    if xl: a.set_xlabel(xl, fontsize=6.5, labelpad=1)
    if yl: a.set_ylabel(yl, fontsize=6.5, labelpad=1)

def _note(self, kind, text):
    """encadré de bas de page (zone 0,05 → 0,10) : barre latérale de couleur, jamais pour de simples étiquettes"""
    assert kind in NOTE_COL, f"nature d'encadré inconnue : {kind} (CONSEIL, INFO, NE PAS OUBLIER, ATTENTION)"
    f = self.fig; col = NOTE_COL[kind]
    f.patches.append(Rectangle((0.04, 0.036), 0.92, 0.047, transform=f.transFigure, fc="#fafafa", ec="#cfcfcf", lw=0.4))
    f.patches.append(Rectangle((0.04, 0.036), 0.006, 0.047, transform=f.transFigure, fc=col, ec="none"))
    t1 = f.text(0.052, 0.071, kind, fontsize=7, weight="bold", color=col, va="center")
    t2 = f.text(0.052, 0.049, text, fontsize=7, va="center", wrap=True)
    self.texts += [t1, t2]
Page.note = _note

def _sec(self, a, x, y, s, w=1.0, fs=9.5):
    """titre de section : capitales grasses + filet doré dessous (axe en coordonnées 0-1)"""
    t = self.text(a, x, y, s.upper(), fontsize=fs, weight="bold", va="center", color="#222")
    a.plot([x, x + w], [y - 0.02, y - 0.02], color=GOLD, lw=0.9, solid_capstyle="butt"); return t
Page.sec = _sec

def _kv(self, a, x, y, label, value="", xv=0.52, fs=7.5, fil=0.0275, bold=False):
    """ligne libellé / valeur : libellé normal, valeur en gras ; filet fin dessous (à fil sous la ligne)"""
    self.text(a, x, y, label, fontsize=fs, va="center", weight="bold" if bold else "normal")
    if value: self.text(a, x + xv, y, value, fontsize=fs, va="center", weight="bold")
    a.plot([x, 1.0], [y - fil, y - fil], color="#d4d4d0", lw=0.4)
Page.kv = _kv

def _ast(self, ref, tag_pos=(0.965, 0.919)):
    """pose, UNE seule fois dans tout le PDF, les astérisques *Vn ancrés sur le chapitre ref"""
    codes = [v for v, r in M.ANCRES.items() if r == ref]
    codes.sort(key=lambda s: int(s[1:]))
    if not codes: return
    t = self.fig.text(tag_pos[0], tag_pos[1], " ".join("*" + c for c in codes), fontsize=8, weight="bold", color="#c0504d", ha="right", va="center")
    self.texts.append(t)
Page.ast = _ast

def dim(pg, a, p0, p1, off, txt, fs=6.5, horiz=True):
    """cote d'architecte : ligne avec flèches, texte au milieu ; off = décalage perpendiculaire (unités de données)"""
    (x0, y0), (x1, y1) = p0, p1
    if horiz: y0 += off; y1 += off; a.plot([p0[0], x0], [p0[1], y0], lw=0.3, color="#666"); a.plot([p1[0], x1], [p1[1], y1], lw=0.3, color="#666")
    else: x0 += off; x1 += off; a.plot([p0[0], x0], [p0[1], y0], lw=0.3, color="#666"); a.plot([p1[0], x1], [p1[1], y1], lw=0.3, color="#666")
    a.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="<->", lw=0.5, color="#333"), zorder=8)
    t = a.text((x0 + x1) / 2, (y0 + y1) / 2, txt, fontsize=fs, ha="center", va="center", zorder=9, rotation=0 if horiz else 90,
               bbox=dict(fc=PALE, ec="none", pad=0.6))
    pg.texts.append(t); return t

def cut_rects(axis, val, keys=None):
    """pièces coupées par le plan axis(0=X,1=Y,2=Z)=val : liste (k, boîte)"""
    i = 2 * axis; out = []
    for k, p in M.PIECES.items():
        if keys is not None and k not in keys: continue
        b = p.box
        if b[i] < val < b[i + 1]: out.append((k, b))
    return out

def draw_cut(pg, a, axis, val, mode, label=True):
    """coupe : mode 'Y' → (X,Z) ; 'X' → (-Y,Z) ; 'Z' → (X,-Y) ; pièces coupées hachurées, autres en fond pâle"""
    def rect(b):
        if mode == "Y": return b[0], b[1], b[4], b[5]
        if mode == "YN": return -b[1], -b[0], b[4], b[5]
        if mode == "X": return -b[3], -b[2], b[4], b[5]
        return b[0], b[1], -b[3], -b[2]
    cut = {k for k, b in cut_rects(axis, val)}
    for k, p in M.PIECES.items():
        h0, h1, v0, v1 = rect(p.box)
        if k in cut:
            a.add_patch(Rectangle((h0, v0), h1 - h0, v1 - v0, fc=M.GROUPES[p.grp][0], ec="#000", lw=0.7, hatch="////", zorder=3))
        else:
            a.add_patch(Rectangle((h0, v0), h1 - h0, v1 - v0, fc="#f4f4f4", ec="#aaa", lw=0.25, zorder=1))
    return cut

def mezz_cut(x):
    """mezzanine dans une coupe à X donné, repère h = -Y : plancher et S1 (le nez est oblique)"""
    P = M.MEZZANINE; n = M.pi(x, 0)
    return [(-n, -min(y for _, y in P["plancher_poly"]), *P["plancher_z"]), (-n, -(n - P["S1_ep"]), *P["S1_z"])]

import textwrap, math
def auto_label(pg, a, text, target, unit=None, fs=6.5, offs=None, bg=True):
    """texte au bout d'une flèche fine (sans cadre, fond très clair), placé sans recouvrir un autre texte ni sortir de l'axe"""
    a.apply_aspect(); r = pg.fig.canvas.get_renderer(); xl, yl = a.get_xlim(), a.get_ylim()
    unit = unit or (xl[1] - xl[0]) / 24
    offs = offs or [(-1, 1), (1, 1), (-1, -1), (1, -1), (0, 1.5), (0, -1.5), (-2, 0), (2, 0), (-2, 1), (2, 1), (-2, -1), (2, -1)]
    axbb = a.get_window_extent(r)
    for sc in (1.0, 1.7, 2.5, 3.5, 5.0):
        for dx, dy in offs:
            t = a.text(target[0] + dx * unit * sc, target[1] + dy * unit * sc, text, fontsize=fs, ha="center", va="center", zorder=9,
                       bbox=dict(fc=PALE, ec="none", pad=0.5) if bg else None)
            bb = t.get_window_extent(r)
            if all(not bb.overlaps(o.get_window_extent(r)) for o in pg.texts if o.get_text()) and \
               axbb.x0 + 2 < bb.x0 and bb.x1 < axbb.x1 - 2 and axbb.y0 + 2 < bb.y0 and bb.y1 < axbb.y1 - 2:
                a.annotate("", xy=target, xytext=(t.get_position()), arrowprops=dict(arrowstyle="-", lw=0.4, color="#444", shrinkA=3, shrinkB=0), zorder=8)
                pg.texts.append(t); return t
            t.remove()
    return None

def table_pages(ref, titre, n, cols, rows, widths, fs=6.2, maxrows=99, ast=None, note=None, sub="", grp=None, ratio=0.92):
    """tableau à cellules multilignes, paginé ; en-tête sombre, lignes alternées, filet sous chaque ligne ;
    page remplie ; grp(ligne) -> clé de groupe : saut de page seulement au changement de groupe (sauf groupe plus long qu'une page)"""
    rows = [[u(str(c)) for c in r] for r in rows]
    cw = [int(w * ratio * W / (fs * 0.0069)) for w in widths]       # caractères par ligne et colonne (approx.)
    lh = fs / 72 / H * 1.25
    ent = lambda r: str(r[0]).startswith("§ ")                           # ligne d'ensemble : bandeau sur toute la largeur
    def nl(r): return 1 if ent(r) else max(len(textwrap.wrap(str(c), max(4, k))) or 1 for c, k in zip(r, cw))
    pages, cur, h = [], [], 0.0
    avail = 0.77 - 0.034
    for r in rows:
        hr = nl(r) * lh + 0.012 + (0.006 if ent(r) else 0)
        if cur and (h + hr > avail or len(cur) >= maxrows):
            carry, keep = [], cur
            if grp:                                   # ne pas couper un groupe : il passe en entier à la page suivante
                k = len(cur)
                while k > 0 and grp(cur[k - 1][0]) == grp(r): k -= 1
                if 0 < k < len(cur) and sum(x[1] for x in cur[k:]) + hr <= avail: carry, keep = cur[k:], cur[:k]
            if keep and ent(keep[-1][0]): carry, keep = [keep[-1]] + carry, keep[:-1]     # jamais un bandeau d'ensemble en bas de page
            pages.append(keep); cur = list(carry); h = sum(x[1] for x in cur)
        cur.append((r, hr)); h += hr
    if cur: pages.append(cur)
    out = []
    for i, pr in enumerate(pages):
        pg = Page(f"{titre} ({i + 1}/{len(pages)})" if len(pages) > 1 else titre, ref, n + i, sub=sub)
        a = pg.fig.add_axes((0.04, 0.13, 0.92, 0.77)); a.set_xlim(0, 1); a.set_ylim(0, 0.77); a.axis("off")
        xs = [sum(widths[:j]) for j in range(len(widths))]
        top = 0.77; hh = 0.034
        a.add_patch(Rectangle((0, top - hh), 1, hh, fc="#222", ec="none"))
        for x, c in zip(xs, cols): pg.text(a, x + 0.004, top - hh / 2, c, color="white", fontsize=fs + 0.8, va="center", weight="bold")
        y = top - hh
        alt = 0
        for j, (r, hr) in enumerate(pr):
            y -= hr
            if ent(r):                                # bandeau d'ensemble : fond doré pâle, titre en gras, filet doré
                a.add_patch(Rectangle((0, y), 1, hr, fc="#efe6cc", ec="none"))
                a.plot([0, 1], [y, y], color=GOLD, lw=0.8, solid_capstyle="butt")
                pg.text(a, 0.004, y + hr / 2 - 0.001, str(r[0])[2:], fontsize=fs + 0.6, weight="bold", va="center"); alt = 0; continue
            if alt % 2 == 0: a.add_patch(Rectangle((0, y), 1, hr, fc=ALT, ec="none"))
            alt += 1
            a.plot([0, 1], [y, y], color="#b9b9b4", lw=0.4, solid_capstyle="butt")      # filet sous chaque ligne
            for x, w, c, k in zip(xs, widths, r, cw):
                pg.text(a, x + 0.004, y + hr - 0.006, "\n".join(textwrap.wrap(str(c), max(4, k))), fontsize=fs, va="top")
        if i == 0 and ast: pg.ast(ast)
        if note and i == len(pages) - 1: pg.note(*note)
        out.append(pg)
    return out

# ---- lecture des plans (maquette lot B) : fenêtre de tracé, étiquettes en marge, légende encadrée ---------
def clip(a, xw, yw, m):
    """limite le tracé à la fenêtre (xw, yw) et réserve une marge m de chaque côté (m = (gauche, droite)) pour les étiquettes"""
    r = Rectangle((xw[0], yw[0]), xw[1] - xw[0], yw[1] - yw[0], transform=a.transData)
    for o in list(a.patches) + list(a.lines): o.set_clip_path(r)
    a.set_xlim(xw[0] - m[0], xw[1] + m[1]); a.set_ylim(*yw)

def side_labels(pg, a, items, xl=None, xr=None, mid=None, fs=6.2):
    """items = [(ID, (h, v))] : étiquettes en colonne à gauche (xl) ou à droite (xr), flèche fine jusqu'à la pièce"""
    if not items: return
    a.apply_aspect(); y0, y1 = a.get_ylim()
    px = a.transData.transform((0, 1))[1] - a.transData.transform((0, 0))[1]
    gap = fs * 1.75 * pg.fig.dpi / 72 / px
    if mid is None: mid = sorted(p[0] for _, p in items)[len(items) // 2]
    left = [i for i in items if xl is not None and (xr is None or i[1][0] < mid)]
    right = [i for i in items if i not in left]
    for x, ha, col in ((xl, "right", left), (xr, "left", right)):
        col = sorted(col, key=lambda i: i[1][1]); ys = []
        for _, p in col: ys.append(max(p[1], (ys[-1] + gap) if ys else y0 + gap))
        top = y1 - gap
        for j in range(len(ys) - 1, -1, -1): ys[j] = min(ys[j], top); top = ys[j] - gap
        for (k, p), y in zip(col, ys):
            t = a.text(x, y, k, fontsize=fs, ha=ha, va="center", zorder=9, weight="bold", bbox=dict(fc=PALE, ec="none", pad=0.8))
            a.annotate("", xy=p, xytext=(x, y), zorder=8, arrowprops=dict(arrowstyle="-", lw=0.4, color="#444", shrinkA=8, shrinkB=0))
            a.plot(*p, marker="o", ms=1.6, color="#000", zorder=9)
            pg.texts.append(t)

def renvois(gs, depuis):
    """colonne « voir » : pages groupées par document (« 7,9 », « C p.8,9 », « 17, C p.4 »)"""
    d = {}
    for g in gs:
        v, p = lieu(g); d.setdefault("" if v == lieu(depuis)[0] else f"{v} p.", []).append(str(p))
    return ", ".join(k + ",".join(ps) for k, ps in d.items()) or "—"

def legend(pg, rect, entries, ref, page, note="", xn=0.20):
    """légende encadrée : ID en gras, nom, page du tableau (« p. ») et autres plans montrant l'élément (« voir »)"""
    for e in entries: CTX["vu"].setdefault(e[0], set()).add(page)
    a = pg.fig.add_axes(rect); a.set_xlim(0, 1); a.set_ylim(0, 1); a.axis("off")
    hin = rect[3] * H; rh = min(0.19, (hin - 0.3) / max(1, len(entries) + (1 if note else 0))) / hin
    fs = min(6.5, rh * hin * 72 * 0.62); used = rh * (len(entries) + (1 if note else 0)) + 0.3 / hin
    a.add_patch(Rectangle((0, 1 - used), 1, used, fc="none", ec="#555", lw=0.7))
    a.add_patch(Rectangle((0, 1 - 0.22 / hin), 1, 0.22 / hin, fc="#222", ec="none"))
    for x, s, ha in ((0.03, "LÉGENDE", "left"), (0.78, "tableau", "right"), (0.97, "voir", "right")):
        pg.text(a, x, 1 - 0.11 / hin, s, fontsize=6.5, color="white", weight="bold", va="center", ha=ha)
    nmax = int(rect[2] * W * 0.46 * (0.78 - xn) / 0.58 / (fs * 0.0075))      # xn : début de la colonne « nom »
    y = 1 - 0.26 / hin
    for i, e in enumerate(entries):
        k, name = e[0], u(e[1]); y -= rh
        if i % 2 == 0: a.add_patch(Rectangle((0.008, y), 0.984, rh, fc=ALT, ec="none"))
        tab = e[2] if len(e) > 2 else CTX["elem"].get({"J7": "J6", "J9": "J6", "J8": "J6"}.get(k, k)); autres = sorted(CTX["vu"].get(k, set()) - {page})
        if len(name) > nmax: name = name[:nmax - 1].rstrip() + "…"
        pg.text(a, 0.03, y + rh / 2, f"{k} :", fontsize=fs, weight="bold", va="center")
        pg.text(a, xn, y + rh / 2, name, fontsize=fs, va="center")
        pg.text(a, 0.78, y + rh / 2, folio(tab, page) if tab else "—", fontsize=fs, va="center", ha="right")
        pg.text(a, 0.97, y + rh / 2, renvois(autres[:2], page), fontsize=fs, va="center", ha="right")
    if note: pg.text(a, 0.03, y - rh / 2, note, fontsize=fs, va="center", color="#555", style="italic")

# ---- cotes et vis (maquette lot C) ------------------------------------------------------------------------
VIS_COUL = {"5×80": "#d62728", "5×70": "#1f4fd8", "4×60": "#1a9641", "4×50": "#e0218a",
            "4×40": "#7b1fa2", "4×30": "#8c5a2b", "4×25": "#00897b"}

def vis(a, x, y, t, ms=6.4):
    """vis : cercle avec croix, une couleur par type"""
    a.plot([x], [y], marker="o", ms=ms, mfc="white", mec=VIS_COUL[t], mew=1.1, zorder=8.5, ls="none")
    a.plot([x], [y], marker="+", ms=ms, mec=VIS_COUL[t], mew=1.0, zorder=8.6, ls="none")

def legende_vis(pg, rect, lignes):
    """lignes = [(type, texte)] ; encadré avec le symbole de chaque type"""
    a = pg.fig.add_axes(rect); a.set_xlim(0, 1); a.set_ylim(0, 1); a.axis("off")
    n = len(lignes) + 1
    a.add_patch(Rectangle((0, 0), 1, 1, fc="none", ec="#555", lw=0.7))
    a.add_patch(Rectangle((0, 1 - 1 / n), 1, 1 / n, fc="#222", ec="none"))
    pg.text(a, 0.04, 1 - 0.5 / n, "VIS (une couleur par type)", fontsize=6.5, color="white", weight="bold", va="center")
    for i, (t, s) in enumerate(lignes):
        y = 1 - (i + 1.5) / n
        vis(a, 0.06, y, t)
        pg.text(a, 0.12, y, t, fontsize=6.5, weight="bold", va="center"); pg.text(a, 0.28, y, s, fontsize=6.5, va="center")

def chaine(pg, a, pts, at, horiz=True, fs=5.8, col="#333", cote=1):
    """cotes cumulées depuis l'origine : pts = [(position, point_de_la_vis)] ; at = ordonnée (ou abscisse) de la ligne
    pts en coordonnées de tracé ; la valeur écrite est |position| ; cote = sens du texte par rapport à la ligne"""
    pos = sorted(p for p, _ in pts)
    if horiz: a.plot([pos[0], pos[-1]], [at, at], lw=0.5, color=col, zorder=7)
    else:     a.plot([at, at], [pos[0], pos[-1]], lw=0.5, color=col, zorder=7)
    dy = a.get_ylim()[1] - a.get_ylim()[0]; off = dy * 0.008 * cote
    for p, q in pts:
        if horiz:
            a.plot([p, p], [q, at], lw=0.25, color="#666", ls=":", zorder=7); a.plot([p], [at], marker="|", ms=4, color=col, zorder=7)
            t = a.text(p, at + off, mm(round(abs(p), 1)), fontsize=fs, rotation=90, ha="center", va="bottom" if cote > 0 else "top", zorder=9, bbox=dict(fc=PALE, ec="none", pad=0.3))
        else:
            a.plot([q, at], [p, p], lw=0.25, color="#666", ls=":", zorder=7); a.plot([at], [p], marker="_", ms=4, color=col, zorder=7)
            t = a.text(at + off, p, mm(round(abs(p), 1)), fontsize=fs, ha="left" if cote > 0 else "right", va="center", zorder=9, bbox=dict(fc=PALE, ec="none", pad=0.3))
        pg.texts.append(t)

def cotes(pg, a, segs, base, pas, horiz=True, fs=5.8, minlen=0, maxrows=9):
    """taille de chaque élément : segs = [(u, v, ligne_de_bord)] en coordonnées de tracé. Intervalles identiques fusionnés,
    rangés du plus court au plus long sur des lignes sans recouvrement : base, base + pas, …  (lot C)"""
    uniq = {}
    for u, v, bord in segs: uniq.setdefault((round(min(u, v), 1), round(max(u, v), 1)), bord)
    rangs = []
    for (u, v), bord in sorted(uniq.items(), key=lambda kv: (kv[0][1] - kv[0][0], kv[0])):
        if v - u < minlen: continue
        for i, r in enumerate(rangs):
            if all(v <= x + 0.5 or u >= y - 0.5 for x, y in r): r.append((u, v)); break
        else:
            i = len(rangs)
            if i >= maxrows: continue
            rangs.append([(u, v)])
        at = base + i * pas
        for p in (u, v):
            a.plot(*(([p, p], [bord, at]) if horiz else ([bord, at], [p, p])), lw=0.25, color="#666", ls=":", zorder=7)
        a.annotate("", xy=(v, at) if horiz else (at, v), xytext=(u, at) if horiz else (at, u), zorder=8,
                   arrowprops=dict(arrowstyle="<->", lw=0.5, color="#333", shrinkA=0, shrinkB=0, mutation_scale=6))
        m = (u + v) / 2
        t = a.text(m if horiz else at, at if horiz else m, mm(round(v - u, 1)), fontsize=fs, ha="center", va="center",
                   rotation=0 if horiz else 90, zorder=9, bbox=dict(fc=PALE, ec="none", pad=0.3))
        pg.texts.append(t)

def positions(a, xs, ys, fx=lambda v: f"{v:g}", fy=lambda v: f"{v:g}", tol=0, rot=90, tolx=None):
    """report des limites des éléments sur les axes : graduations et quadrillage à ces positions (lot C)"""
    def fus(vs, t):                                  # valeurs triées, sans doublon ni valeurs à moins de t l'une de l'autre
        out = []
        for v in sorted(set(round(v, 1) for v in vs)):
            if not out or v - out[-1] > t: out.append(v)
        return out
    xs, ys = fus(xs, tol if tolx is None else tolx), fus(ys, tol)
    a.set_xticks(xs); a.set_xticklabels([fx(round(v, 1)) for v in xs], rotation=rot)
    a.set_yticks(ys); a.set_yticklabels([fy(round(v, 1)) for v in ys])

def rects(vue, keys):
    """{clé: (h0, h1, v0, v1)} dans la vue (SUD, EST, NORD ou DESSUS) ; bornes hors cadre non rognées"""
    out = {}
    for k in keys:
        b = M.PIECES[k].box
        out[k] = (b[0], b[1], -b[3], -b[2]) if vue == "DESSUS" else box_rect(vue, b)
    return out
