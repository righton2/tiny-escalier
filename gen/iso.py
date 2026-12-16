"""Perspectives axonométriques (SE / NE) : projection, tri de profondeur par relation d'ordre des boîtes, faces ombrées.
Aucune cote ici : tout vient de model/model.py."""
import math
from matplotlib.patches import Polygon
import lib
from lib import M

PHI = math.radians(24)
S2 = math.sqrt(2) / 2
CAM = {  # r = vecteur écran-droite (x,y), d = vers l'observateur ; faces visibles : +x, (+y | -y), +z
 "SE": dict(r=(S2, -S2), d=(S2, S2), fy=+1, shade=(1.0, 0.92, 0.80)),
 "NE": dict(r=(-S2, -S2), d=(S2, -S2), fy=-1, shade=(1.0, 0.92, 0.80)),
}
WOOD = {"CP bouleau 21": "#e9d1a3", "CP peuplier 15": "#dfc596", "CP 12": "#dfc596", "P9": "#dfc596", "P6": "#dfc596",
        "Sapin": "#cfa968", "Acier": "#7d838a", "CP Twin": "#8d9096", "—": "#f4f4f4"}

def proj(cam, x, y, z):
    c = CAM[cam]; sx = c["r"][0] * x + c["r"][1] * y; dd = c["d"][0] * x + c["d"][1] * y
    return sx, z * math.cos(PHI) - dd * math.sin(PHI)

def piece_poly(k):
    """polygone (x,y) de la pièce : forme réelle pour les pièces obliques, rectangle sinon"""
    x0, x1, y0, y1, z0, z1 = M.PIECES[k].box
    if k in M.OBLIQUES:
        o = M.OBLIQUES[k]; lo = o[1]
        if o[0] == "const": return [(x0, M.pi(x0, lo)), (x1, M.pi(x1, lo)), (x1, y1), (x0, y1)]
        return [(x0, M.pi(x0, lo)), (x1, M.pi(x1, lo)), (x1, M.pi(x1, o[2])), (x0, M.pi(x0, o[2]))]
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

def mat_color(mat):
    for k, v in WOOD.items():
        if mat.startswith(k): return v
    return "#cccccc"

def shade(hexc, f):
    h = hexc.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02x%02x%02x" % tuple(min(255, int(c * f)) for c in (r, g, b))

def solid(a, cam, poly, z0, z1, color, ec="#333", lw=0.25, z=2, alpha=1.0, hatch=None):
    """extrusion d'un polygone (x,y) entre z0 et z1 : dessus + parois tournées vers l'observateur"""
    c = CAM[cam]; sh = c["shade"]; n = len(poly)
    area = sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n))
    sgn = 1 if area > 0 else -1
    for i in range(n):
        (xa, ya), (xb, yb) = poly[i], poly[(i + 1) % n]
        nx, ny = sgn * (yb - ya), -sgn * (xb - xa)           # normale sortante
        if nx * c["d"][0] + ny * c["d"][1] <= 1e-9: continue
        f = sh[1] if abs(nx) >= abs(ny) else sh[2]
        pts = [proj(cam, xa, ya, z0), proj(cam, xb, yb, z0), proj(cam, xb, yb, z1), proj(cam, xa, ya, z1)]
        a.add_patch(Polygon(pts, fc=shade(color, f), ec=ec, lw=lw, zorder=z, alpha=alpha))
    a.add_patch(Polygon([proj(cam, x, y, z1) for x, y in poly], fc=shade(color, sh[0]), ec=ec, lw=lw, zorder=z, alpha=alpha, hatch=hatch))

def order(cam, keys):
    """tri topologique far -> near ; A devant B si A est séparée de B du côté de l'observateur"""
    c = CAM[cam]; B = {k: M.PIECES[k].box for k in keys}
    def front(a, b):
        return a[0] >= b[1] or (a[2] >= b[3] if c["fy"] > 0 else a[3] <= b[2]) or a[4] >= b[5]
    def ivals(b):
        """projection d'une boîte sur les 3 normales d'arêtes de son hexagone écran"""
        pts = [proj(cam, x, y, z) for x in b[0:2] for y in b[2:4] for z in b[4:6]]
        e = [(1.0, 0.0)] + [(-v[1], v[0]) for v in (proj(cam, 1, 0, 0), proj(cam, 0, 1, 0))]
        return [(min(a * x + b_ * y for x, y in pts), max(a * x + b_ * y for x, y in pts)) for a, b_ in e]
    I = {k: ivals(B[k]) for k in keys}
    def recouvre(j, k):                                  # les deux silhouettes se superposent à l'écran
        return all(min(u1, v1) - max(u0, v0) > 0.5 for (u0, u1), (v0, v1) in zip(I[j], I[k]))
    behind = {k: [j for j in keys if j != k and recouvre(j, k) and front(B[k], B[j]) and not front(B[j], B[k])] for k in keys}
    out, seen = [], set()
    def visit(k):
        if k in seen: return
        seen.add(k)
        for j in behind[k]: visit(j)
        out.append(k)
    for k in sorted(keys, key=lambda k: (B[k][4], B[k][0] * c["d"][0] + B[k][2] * c["d"][1])): visit(k)
    return out

def bounds(cam, keys):
    pts = [proj(cam, x, y, z) for k in keys for x in M.PIECES[k].box[0:2] for y in M.PIECES[k].box[2:4] for z in M.PIECES[k].box[4:6]]
    return pts

def draw_iso(pg, a, cam, keys=None, color_mode="gris", ossature=False, fenetres=False, mezzanine=True,
             ylim=(-950, 1000), zmax=2200, ids=None):
    """color_mode : 'gris' (gris du groupe), 'bois' (couverture bois), 'blueprint' (traits clairs sur fond bleu),
    'blueprint_nb' (traits noirs sur fond blanc, gris clairs : impression laser noir et blanc)"""
    keys = list(keys or M.PIECES.keys())
    allpts = []
    pal = PAL.get(color_mode); bp = pal is not None
    EC, LW = (pal["ec"], pal["lw"]) if bp else ("#333", 0.25)
    # sol (plancher Z=0) : bande de repère
    floor = [(0, ylim[0]), (1400, ylim[0]), (1400, ylim[1]), (0, ylim[1])]
    a.add_patch(Polygon([proj(cam, x, y, 0) for x, y in floor], fc=pal["sol"] if bp else "#e8e8e8" if color_mode == "gris" else "#efe9dc", ec=pal["bord"] if bp else "#aaa", lw=0.3, zorder=0.5))
    # mur gauche : plan X = 0 (+ prismes d'ossature X -45 -> 0)
    wall = [(0, ylim[0], 0), (0, ylim[1], 0), (0, ylim[1], zmax), (0, ylim[0], zmax)]
    a.add_patch(Polygon([proj(cam, *p) for p in wall], fc=pal["mur"] if bp else "#f3f3f3" if color_mode == "gris" else "#ebe6da", ec=pal["bord"] if bp else "#bbb", lw=0.3, zorder=0.6))
    if ossature:
        for k, (d, y0, y1, z0, z1, sec, role) in M.OSSATURE.items():
            yy0, yy1 = max(y0, ylim[0]), min(y1, ylim[1]); zz1 = min(z1, zmax)
            if yy0 < yy1 and z0 < zz1:
                solid(a, cam, [(-45, yy0), (0, yy0), (0, yy1), (-45, yy1)], z0, zz1, pal["oss"] if bp else M_OR, ec=pal["oss_ec"] if bp else "#a55a00", lw=0.25, z=0.8, alpha=pal["oss_a"] if bp else 0.45)
    if fenetres:
        for k, (y0, y1, z0, z1) in M.FENETRES.items():
            a.add_patch(Polygon([proj(cam, -1, y0, z0), proj(cam, -1, y1, z0), proj(cam, -1, y1, z1), proj(cam, -1, y0, z1)],
                                fc=pal["fen_fc"] if bp else "#9ed9ea", ec=pal["fen_ec"] if bp else "#3b8aa3", lw=0.6, alpha=pal["fen_a"] if bp else 0.65, zorder=0.9))
    for i, k in enumerate(order(cam, keys)):
        p = M.PIECES[k]
        if bp: col = pal.get(p.grp, pal["autre"])
        elif color_mode == "bois": col = WOOD["Sapin"] if p.mat.startswith("Sapin") else mat_color(p.mat)
        else: col = M.GROUPES[p.grp][0]
        if k == "FRIGO" and color_mode == "bois": col = "#fafafa"
        solid(a, cam, piece_poly(k), p.box[4], p.box[5], col, ec=EC, lw=LW, z=2 + i * 1e-3)
    if mezzanine:                                        # au-dessus de tout : peinte en dernier, en transparence
        P = M.MEZZANINE; xm = 1400; yn = max(ylim[0], min(y for _, y in P["plancher_poly"])); g = color_mode == "gris"
        solid(a, cam, [(0, M.pi(0, 0) - 80), (xm, M.pi(xm) - 80), (xm, M.pi(xm)), (0, 0)], P["S1_z"][0], P["S1_z"][1], pal["s1"] if bp else "#b8b8b8" if g else "#cfa968", ec=EC, lw=LW, z=4.0, alpha=0.55)
        solid(a, cam, [(0, 0), (xm, M.pi(xm)), (xm, yn), (0, yn)], P["plancher_z"][0], P["plancher_z"][1], pal["mz"] if bp else "#c9c9c9" if g else "#d9c9a8", ec=pal["mz_ec"] if bp else "#777", z=4.1, alpha=pal["mz_a"] if bp else 0.45, hatch="////" if g or bp else None)
        if cam == "SE":                                  # platines au sud du nez : devant S1
            for k in M.PLATINES:
                if k in keys: solid(a, cam, piece_poly(k), M.PIECES[k].box[4], M.PIECES[k].box[5], pal["PL"] if bp else M.GROUPES[M.PIECES[k].grp][0] if g else mat_color(M.PIECES[k].mat), ec=EC, lw=LW, z=4.5)
    a.iso_keys = keys
    pts = [proj(cam, x, y, z) for x in (0, 1400) for y in ylim for z in (0, zmax)]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    a.set_xlim(min(xs) - 60, max(xs) + 60); a.set_ylim(min(ys) - 60, max(ys) + 60)
    return a

M_OR = "#f28c28"

# couverture blueprint : bleus par famille de pièces (marches claires, panneaux moyens, sapin sombre)
BP = {"sol": "#134a86", "mur": "#144579", "oss": "#6fb3ea", "autre": "#2f6cb0", "PL": "#dbeaff",
      "M": "#5b95d1", "PT": "#4d88c4", "ENV": "#1a4f8c",
      "L": "#1f5a9c", "LM": "#1f5a9c", "Tv": "#1f5a9c", "Tm": "#1f5a9c", "Ta": "#1f5a9c", "FM": "#1f5a9c", "TQ": "#1f5a9c", "LL": "#1f5a9c"}

def triad_iso(pg, a, cam, origin=None, L=None):
    """repère de la perspective : mêmes directions que le dessin, posé contre lui"""
    x0, y0 = proj(cam, 0, 0, 0); v = []
    for d, n in (((1, 0, 0), "X"), ((0, 1, 0), "Y"), ((0, 0, 1), "Z")):
        x, y = proj(cam, *d); v.append((x - x0, y - y0, n))
    m = max(math.hypot(dx, dy) for dx, dy, _ in v)
    pg.triad(a, None, [(dx / m, dy / m, n) for dx, dy, n in v], 0)

def visible_point(cam, k, keys):
    """point écran d'une face tournée vers l'observateur que rien ne masque (hors mezzanine transparente), sinon None"""
    c = CAM[cam]; d = (c["d"][0], c["d"][1], math.tan(PHI)); x0, x1, y0, y1, z0, z1 = M.PIECES[k].box
    mid = lambda a, b: [a + (b - a) * t for t in (0.5, 0.3, 0.7, 0.12, 0.88)]
    pts = [(x, y, z1) for x in mid(x0, x1) for y in mid(y0, y1)]
    pts += [(x1, y, z) for y in mid(y0, y1) for z in mid(z0, z1)]
    pts += [(x, y1 if c["fy"] > 0 else y0, z) for x in mid(x0, x1) for z in mid(z0, z1)]
    def masque(p):
        for j in keys:
            if j == k: continue
            b = M.PIECES[j].box; lo, hi = 0.5, 1e9
            for i in range(3):
                t0 = (b[2 * i] - p[i]) / d[i]; t1 = (b[2 * i + 1] - p[i]) / d[i]
                lo = max(lo, min(t0, t1)); hi = min(hi, max(t0, t1))
            if hi - lo > 1: return True
        return False
    for p in pts:
        if not masque(p): return proj(cam, *p)
    return None

def label_ids(pg, a, cam, ids, unit=None):
    """étiquettes courtes (flèche fine) posées uniquement sur une partie visible de la pièce ; retourne les ID posés"""
    posees = []
    for k in ids:
        p = visible_point(cam, k, a.iso_keys)
        if p and lib.auto_label(pg, a, k, p, unit=unit, fs=6.5): posees.append(k)
    return posees

_NB_SAPIN = "#bdbdbd"
PAL = {
 "blueprint": dict(BP, ec="#e8f2ff", lw=0.45, bord="#8fb4de", oss_ec="#cfe6ff", oss_a=0.4, fen_fc="#9ed9ea", fen_ec="#e8f2ff", fen_a=0.5, s1="#7aa6d6", mz="#5b8fcf", mz_ec="#cfe6ff", mz_a=0.4),
 "blueprint_nb": dict(sol="#f5f5f5", mur="#fbfbfb", oss="#b5b5b5", autre="#ececec", PL="#8c8c8c", M="#d2d2d2", PT="#c6c6c6", ENV="#ffffff",
                      **{g: _NB_SAPIN for g in ("L", "LM", "Tv", "Tm", "Ta", "FM", "TQ", "LL")},
                      ec="#000000", lw=0.55, bord="#777777", oss_ec="#555555", oss_a=0.55, fen_fc="#ffffff", fen_ec="#000000", fen_a=0.9,
                      s1="#c8c8c8", mz="#dcdcdc", mz_ec="#444444", mz_a=0.45),
}
