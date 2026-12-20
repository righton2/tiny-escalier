"""Chapitres : 3 (suite), 4 (éléments), 5 (débit), 6 (mise en œuvre), 7 (vigilances)."""
import json, os, math, collections, re
import lib, iso
from lib import M, Page, Rectangle, Polygon, plt, auto_label, dim, ticks, CTX, table_pages
from reg import chap
from chapters_a import ossature_est, KEYS_ESC, FMT_Y, nom_oss
from ens import JOUE, ZONES, REELLES, joue_emprise, dims3, ENSEMBLES, ENS_DE, TIROIRS

# ------------------------------------------------------------------ chapitre 3 (suite)
R1, R2, RL = (0.045, 0.13, 0.335, 0.75), (0.405, 0.13, 0.335, 0.75), (0.755, 0.235, 0.228, 0.665)    # deux coupes + légende

def small_cut(pg, rect, axis, val, mode, xw, yw, xt, yt, xl, yl, xf, title, mz=None, avant=None, extra=(), sol=False, mz_z=2.8, m=None):
    """coupe avec toutes les pièces coupées étiquetées en marge ; retourne la liste (ID, point) étiquetée
    mz : rectangles de mezzanine (par défaut : coupe à X) ; avant(a) : tracés ajoutés avant le cadrage ; extra : étiquettes en plus"""
    a = pg.fig.add_axes(rect); a.set_aspect("equal", adjustable="box")
    cut = lib.draw_cut(pg, a, axis, val, mode); ticks(a, xt, yt, xl, yl, xfmt=xf)
    pg.text(a, 0.5, 1.02, title, transform=a.transAxes, ha="center", fontsize=7.5, weight="bold")
    if mz is None: mz = lib.mezz_cut(val) if axis == 0 else []
    for h0, h1, z0, z1 in mz: a.add_patch(Rectangle((h0, z0), h1 - h0, z1 - z0, fc="#cfcfcf", ec="#555", lw=0.4, hatch="\\\\", zorder=mz_z))
    if sol: a.plot([xw[0], xw[1]], [0, 0], color="k", lw=0.8)
    if avant: avant(a)
    rc = {}
    for k in cut:
        h0, h1, v0, v1 = lib.cut_rect(mode, M.PIECES[k].box); h0, h1, v0, v1 = max(h0, xw[0]), min(h1, xw[1]), max(v0, yw[0]), min(v1, yw[1])
        if h0 < h1 and v0 < v1: rc[k] = (h0, h1, v0, v1)
    if rc:                                                               # lot C : taille des pièces coupées, positions sur les axes
        yw = (yw[0] - 140, yw[1]); hmin = min(r[0] for r in rc.values()); w = xw[1] - xw[0]
        lib.cotes(pg, a, [(r[0], r[1], r[2]) for r in rc.values()], yw[0] + 180, -70, minlen=w / 6, maxrows=2, fs=5.4)
        lib.cotes(pg, a, [(r[2], r[3], r[0]) for r in rc.values()], hmin - 45, -70, horiz=False, minlen=w / 6, maxrows=2, fs=5.4)
        lib.positions(a, [v for r in rc.values() for v in r[:2]], [v for r in rc.values() for v in r[2:]],
                      fx=lambda v: xf(v) if xf else f"{v:g}", tol=w / 25, rot=0)
        a.set_ylim(*yw)
    m = m or lib.marge(rect, (xw[1] - xw[0], yw[1] - yw[0]))
    lib.clip(a, xw, yw, (m, m))
    items = []
    for k in M.PIECES:
        if k not in cut: continue
        h0, h1, v0, v1 = lib.cut_rect(mode, M.PIECES[k].box); h0, h1, v0, v1 = max(h0, xw[0]), min(h1, xw[1]), max(v0, yw[0]), min(v1, yw[1])
        if h0 < h1 and v0 < v1: items.append((k, ((h0 + h1) / 2, (v0 + v1) / 2)))
    items += list(extra)
    if any(z1 > yw[0] and z0 < yw[1] and h0 < xw[1] and h1 > xw[0] for h0, h1, z0, z1 in mz):
        h0, h1, z0, z1 = mz[-1]; items.append(("Mezz.", ((max(h0, xw[0]) + min(h1, xw[1])) / 2, (z0 + min(z1, yw[1])) / 2)))
    lib.side_labels(pg, a, items, xl=xw[0] - 45, xr=xw[1] + 45)
    return items

def legende_coupes(pg, listes, ref, n, note=""):
    """légende commune à plusieurs coupes : chaque ID une fois, dans l'ordre du modèle"""
    ids = [k for k in list(M.PIECES) + list(M.OSSATURE) + list(M.FENETRES) + ["Mezz."] if any(k == i for lst in listes for i, _ in lst)]
    lib.legend(pg, RL, [(k, nom_oss(k)) for k in ids], ref, n, note=note)

@chap("3.3", "Coupes A, B, C et D", late=True)
def c33(n):
    sudx = (-100, 1400); yw = (-100, 2300); zt = list(range(0, 2800, 500))
    mzS = [(0, 1400, *M.MEZZANINE["plancher_z"]), (0, 1400, *M.MEZZANINE["S1_z"])]
    xt = list(range(0, 1400, 250))
    p1 = Page("Coupes A (Y 200mm) et B (Y 700mm) — vue SUD, on regarde vers le nord", "3.3", n, sub="Volées 1 et 2, frigo et penderie")
    i1 = small_cut(p1, R1, 1, 200, "Y", sudx, yw, xt, zt, "X (mm)", "Z (mm)", None, "Coupe A à Y 200mm : volée 2 et frigo", mz=mzS, sol=True, mz_z=1)
    i2 = small_cut(p1, R2, 1, 700, "Y", sudx, yw, xt, zt, "X (mm)", "Z (mm)", None, "Coupe B à Y 700mm : volée 1 et penderie", mz=mzS, sol=True, mz_z=1)
    legende_coupes(p1, (i1, i2), "3.3", n)
    p1.triad(p1.fig.axes[0], None, [(1, 0, "X"), (0, 1, "Z")], 0, cote="gauche"); p1.triad(p1.fig.axes[1], None, [(1, 0, "X"), (0, 1, "Z")], 0)
    p2 = Page("Coupes C (X 405mm, vue EST) et D (Y −600mm, vue NORD)", "3.3", n + 1, sub="Nez, platines, tiroirs, mur, cavité et fenêtre")
    def mur(a):                                                       # ossature coupée à Y −600 et Fen-C, dans le plan du mur (X < 0)
        for k, (d, y0, y1, z0, z1, sec, role) in M.OSSATURE.items():
            if y0 <= -600 <= y1: a.add_patch(Rectangle((0, z0), 45, z1 - z0, fc=lib.ORANGE, ec="#a55a00", lw=0.4, alpha=0.6, zorder=2))
        fy0, fy1, fz0, fz1 = M.FENETRES["Fen-C"]; a.add_patch(Rectangle((0, fz0), 45, fz1 - fz0, fc=lib.BLEU, ec="#3b8aa3", lw=0.5, zorder=2.5))
    extra = [(k, (22, (v[3] + v[4]) / 2)) for k, v in M.OSSATURE.items() if v[1] <= -600 <= v[2]] + [("Fen-C", (22, (M.FENETRES["Fen-C"][2] + M.FENETRES["Fen-C"][3]) / 2))]
    i3 = small_cut(p2, R1, 0, 405, "X", (-1000, 950), yw, list(range(-1000, 951, 250)), zt, "Y (mm)", "Z (mm)", lambda v: f"{-v:g}", "Coupe C à X 405mm : nez, platines, tiroirs", mz=lib.mezz_cut(405), sol=True)
    i4 = small_cut(p2, R2, 1, -600, "YN", (-1400, 150), yw, list(range(-1250, 101, 250)), zt, "−X (mm) : mur à droite", "Z (mm)", lambda v: f"{-v:g}", "Coupe D à Y −600mm : mur, cavité, plan, Fen-C",
                   mz=[(-1400, 0, *M.MEZZANINE["plancher_z"]), (-1400, 0, *M.MEZZANINE["S1_z"])], avant=mur, extra=extra, sol=True)
    legende_coupes(p2, (i3, i4), "3.3", n + 1, note="orange : ossature ; bleu : fenêtre")
    p2.triad(p2.fig.axes[0], None, [(-1, 0, "Y"), (0, 1, "Z")], 0, cote="gauche"); p2.triad(p2.fig.axes[1], None, [(-1, 0, "X"), (0, 1, "Z")], 0)
    p2.note("INFO", "Les coupes A et B regardent vers le nord (vue SUD) ; C se voit depuis l'est ; D depuis le nord, mur à droite, ossature en orange. La coupe E (horizontale) est au chapitre 2.1 (document A).")
    return [p1, p2]

@chap("3.4", "Tableau des fixations")
def c34(n):
    rows = [[r, v, q, e, c, nt] for r, v, q, e, c, nt in M.FIXATIONS]
    tot = collections.Counter()
    for r, v, q, e, c, nt in M.FIXATIONS: tot[v] += q
    rows.append(["Total", " ; ".join(f"{v} : {q}" for v, q in tot.items()), "", "", "", "hors vis de liaison de Tv4, de AP2 et tourillons, pas encore définies"])
    out = table_pages("3.4", "Tableau des fixations", n, ["Réf.", "Vis", "Qté", "Élément", "Fixé sur", "Position et remarque"], rows, [.10, .13, .05, .12, .14, .46], fs=7, ast="3.4",
                      sub="Vis par fixation, élément fixé et position")
    for i, pg in enumerate(out):                                   # page du tableau de chaque vis F (légendes du 3.1)
        for t in pg.texts:
            m = re.fullmatch(r"F(\d+)(?:-F(\d+))?", t.get_text())
            if m: lib.CTX["elem"].update({f"F{j}": n + i for j in range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1)})
    return out

@chap("3.5", "Éléments de fixation")
def c35(n):
    rows = []
    for k in ("FM1", "FM2", "FM3", "Tm6", "TQ1", "PL1", "PL2", "L7", "Tv4", "Tv6", "AP2"):
        p = M.PIECES[k]; d = dims3(k); b = p.box
        rows.append([k, p.desc, p.mat, f"{d[0]:g} × {d[1]:g} × {d[2]:g}mm", f"X {b[0]:g}–{b[1]:g} ; Y {b[2]:.0f}–{b[3]:.0f} ; Z {b[4]:g}–{b[5]:g}", p.role])
    rows += [["Bande de joint", "Tescon Vana ou butyle, 50mm", "—", "≈ 2 m", "sous FM1 (400mm), FM2 (400mm), FM3 (1060mm)", "vis 5×80 à travers, patch sous chaque tête"],
             ["Paumelles", "3 de surface", "—", "—", "Z 180, 565, 950 sur FM3 et PP", "V9"]]
    return table_pages("3.5", "Éléments de fixation", n, ["ID", "Désignation", "Matériau", "Dimensions", "Position", "Rôle"], rows, [.08, .20, .13, .15, .22, .22], fs=6.8, sub="Tasseaux, platines, bande de joint et paumelles")

# ------------------------------------------------------------------ chapitre 4
@chap("4.1", "Penderie et tiroirs", late=True)
def c41(n):
    pg = Page("Penderie (coupe Y-Z à X 100mm) et tiroirs T1-T3 (coupe à X 600mm)", "4.1", n, sub="Coupes sur la penderie, les niches et les tiroirs")
    i1 = small_cut(pg, R1, 0, 100, "X", (-950, 100), (-100, 2100), list(range(-750, 101, 250)), list(range(0, 2001, 250)), "Y (mm)", "Z (mm)", lambda v: f"{-v:g}",
                   "Coupe à X 100mm : penderie P")
    i2 = small_cut(pg, R2, 0, 600, "X", (-950, 100), (-100, 1300), list(range(-750, 101, 250)), list(range(0, 1301, 250)), "Y (mm)", "Z (mm)", lambda v: f"{-v:g}",
                   "Coupe à X 600mm : niche N4, tiroirs, plan")
    legende_coupes(pg, (i1, i2), "4.1", n)
    pg.triad(pg.fig.axes[0], None, [(-1, 0, "Y"), (0, 1, "Z")], 0, cote="gauche")
    pg.triad(pg.fig.axes[1], None, [(-1, 0, "Y"), (0, 1, "Z")], 0)
    pg.ast("4.1"); pg.note("ATTENTION", "T1 (tiroir du bas) maintenu : la lisse L2 est raccourcie à X 836–1238, il n'y a plus de lisse sous sa façade ni sous son fond (V25, D03).")
    return [pg]

@chap("4.2", "Niches et étagères", late=True)
def c42(n):
    pg = Page("Niches N1 à N4 (vue SUD) et étagères", "4.2", n, sub="Position des niches et de leurs étagères")
    rect = (0.045, 0.41, 0.66, 0.49)
    a = pg.fig.add_axes(rect); a.set_aspect("equal", adjustable="box")
    lib.draw_vue(pg, a, "SUD", pieces=set(M.PIECES) - set(M.ENVIRONNEMENT) - set(M.PLAN_DE_TRAVAIL))
    ticks(a, list(range(400, 1301, 100)), list(range(0, 951, 250)), "X (mm)", "Z (mm)")
    xw, yw = (380, 1320), (-200, 960); items, ent = [], []
    nic = [(nm, *(float(v) for v in x.split("–")), *(float(v) for v in z.split("–"))) for nm, x, z, *_ in M.NICHES]
    lib.cotes(pg, a, [(x0, x1, z0) for _, x0, x1, z0, z1 in nic], -45, -45, maxrows=3, fs=5.6)
    lib.cotes(pg, a, [(z0, z1, x1) for _, x0, x1, z0, z1 in nic], 1290, 40, horiz=False, maxrows=3, fs=5.6)
    lib.positions(a, [v for _, x0, x1, z0, z1 in nic for v in (x0, x1)], [v for _, x0, x1, z0, z1 in nic for v in (z0, z1)], tol=14, rot=0)
    for nm, x, z, *_ in M.NICHES:
        x0, x1 = (float(v) for v in x.split("–")); z0, z1 = (float(v) for v in z.split("–"))
        a.add_patch(Rectangle((x0, z0), x1 - x0, z1 - z0, fc="none", ec="#7e57a8", lw=1.0, ls="--", zorder=7))
        items.append((nm, ((x0 + x1) / 2, (z0 + z1) / 2))); ent.append((nm, f"Niche {nm} (contour violet en tirets)", n))
    for k, p in M.PIECES.items():
        if p.grp != "E": continue
        v = lib.visible("SUD", k)
        if v and xw[0] < v[0] < xw[1] and yw[0] < v[1] < yw[1]: items.append((k, v)); ent.append((k, p.desc))
    mg = lib.marge(rect, (940, 1020)); lib.clip(a, xw, yw, (mg, mg))
    lib.side_labels(pg, a, items, xl=xw[0] - 45, xr=xw[1] + 45)
    lib.legend(pg, (0.725, 0.41, 0.265, 0.49), ent, "4.2", n)
    rows = [[nm, x, z, bas, haut, g, d, ci] for nm, x, z, bas, haut, g, d, ci in M.NICHES]
    t = pg.fig.add_axes((0.04, 0.13, 0.92, 0.22)); t.set_xlim(0, 1); t.set_ylim(0, 1); t.axis("off")
    cols = ["Niche", "X", "Z intérieur", "Bas", "Haut", "Gauche", "Droite", "Cloison"]; xs = [0, .08, .22, .36, .50, .64, .78, .90]
    t.add_patch(Rectangle((0, .82), 1, .12, fc="#222", ec="none"))
    for x, c in zip(xs, cols): pg.text(t, x + .005, .88, c, color="white", fontsize=7, va="center", weight="bold")
    for i, r in enumerate(rows):
        y = .82 - .13 * (i + 1)
        if i % 2 == 0: t.add_patch(Rectangle((0, y), 1, .13, fc=lib.ALT, ec="none"))
        t.plot([0, 1], [y, y], color="#b9b9b4", lw=0.4, solid_capstyle="butt")                 # filet sous chaque ligne
        r = [r[0], f"{r[1]}mm", f"{r[2]}mm"] + list(r[3:])
        for x, v in zip(xs, r): pg.text(t, x + .005, y + .065, v, fontsize=7, va="center")
    pg.text(t, 0, 0.1, lib.u("N5 : Y 375–562,5, Z 1102–1329 ; fermée au sud (CM6), ouverte à l'est par une fenêtre dans J6."), fontsize=7, va="center")
    pg.ast("4.2"); pg.note("ATTENTION", "Fonds de N1/N2 sur planchers E7/E8 (V1) ; stabilité de la volée 1 sans J1, J2, J4 : à contrôler avant collage (V4).")
    return [pg]

def sapin_keys(): return [k for k, p in M.PIECES.items() if p.mat.startswith("Sapin") or p.grp in ("PL", "FM")]

@chap("4.3", "Renforts en sapin (vue de dessus)", late=True)
def c43(n):
    pg = Page("Renforts en sapin : vue de dessus (sapin gris foncé, panneaux transparents)", "4.3", n, sub="Sections et longueurs des tasseaux de renfort"); a = pg.ax(lib.PLAN)
    sap = set(sapin_keys())
    for k, p in sorted(M.PIECES.items(), key=lambda kv: kv[1].box[5]):
        if k in M.ENVIRONNEMENT or k in ("PT", "PTa"): continue
        poly = iso.piece_poly(k)
        dark = k in sap
        a.add_patch(Polygon([(x, -y) for x, y in poly], fc="#555" if dark else "#eeeeee", ec="#222" if dark else "#aaa", lw=0.4, alpha=1.0 if dark else 0.55, zorder=3 if dark else 1))
    a.add_patch(Rectangle((-45, -950), 45, 1900, fc=lib.ORANGE, ec="#a55a00", lw=0.4, alpha=0.45, zorder=1))
    a.plot([x for x, y in M.MEZZANINE["plancher_poly"] + M.MEZZANINE["plancher_poly"][:1]], [-y for x, y in M.MEZZANINE["plancher_poly"] + M.MEZZANINE["plancher_poly"][:1]], color="#555", lw=0.6, ls=":")
    xw, yw = (-120, 1500), (-950, 950)
    ticks(a, list(range(0, 1500, 250)), list(range(-750, 751, 250)), "X (mm)", "Y (mm)", yfmt=FMT_Y)
    pg.triad(a, (1300, 120), [(1, 0, "X"), (0, 1, "−Y")], 120)
    items, ent = [], []
    for k in ("L1", "L2", "L3", "L4", "L5", "LM", "Tm6", "FM1", "FM2", "FM3", "TQ1", "Tv1", "Tv2", "Tv3", "L7", "Tv4", "Tv6", "AP2"):
        b = M.PIECES[k].box; d = dims3(k)
        items.append((k, ((b[0] + b[1]) / 2, -(b[2] + b[3]) / 2))); ent.append((k, f"{d[2]:g}×{d[1]:g}, L {d[0]:g}mm : {M.PIECES[k].desc}"))
    Rs = lib.rects("DESSUS", [k for k, _ in items])
    lib.cotes(pg, a, [(r[0], r[1], r[2]) for r in Rs.values()], -880, -40, minlen=100, maxrows=2, fs=5.4)
    lib.cotes(pg, a, [(r[2], r[3], r[1]) for r in Rs.values()], 1290, 40, horiz=False, minlen=100, maxrows=2, fs=5.4)
    lib.positions(a, [v for r in Rs.values() for v in r[:2]], [v for r in Rs.values() for v in r[2:]], fy=FMT_Y, tol=22)
    mg = lib.marge(lib.PLAN, (1620, 1900)); lib.clip(a, xw, yw, (mg, mg))
    lib.side_labels(pg, a, items, xl=xw[0] - 45, xr=xw[1] + 45)
    lib.legend(pg, lib.LEG, ent, "4.3", n, note="orange : ossature du mur")
    return [pg]

@chap("4.4", "Renforts : perspective depuis le sud-est", late=True)
def c44(n):
    pg = Page("Renforts : perspective depuis le sud-est (sapin et platines)", "4.4", n, sub="Position des renforts dans l'escalier"); a = pg.ax(lib.PLAN)
    keys = [k for k in sapin_keys() if k not in M.ENVIRONNEMENT]
    iso.draw_iso(pg, a, "SE", keys=keys + ["M8"], ossature=True, fenetres=False, mezzanine=False, zmax=2200)
    iso.triad_iso(pg, a, "SE")
    ids = iso.label_ids(pg, a, "SE", ["FM1", "FM2", "FM3", "Tm6", "TQ1", "PL1", "PL2", "L7", "Tv4", "Tv6", "AP2", "LM", "L1", "L2", "Ta14"])
    lib.legend(pg, lib.LEG, [(k, M.PIECES[k].desc) for k in ids], "4.4", n, note="orange : ossature du mur")
    return [pg]

@chap("4.5", "Tableau des éléments")
def c45(n):
    def ligne(k):
        if k in TIROIRS:
            mat, desc, (a_, b_, c_) = TIROIRS[k]
            return [k, desc + " (indicatif)", mat, f"{a_:g} × {b_:g} × {c_:g}mm", "—", "—", "—"]
        p = M.PIECES[k]; d = dims3(k)
        if k == "J6":
            bx = [M.PIECES[j].box for j in JOUE]
            return [k, "Joue unique en gradins C6-C8", p.mat, f"{d[0]:g} × {d[1]:g} × {d[2]:g}mm", f"{bx[0][0]:g}–{bx[0][1]:g}mm", f"{min(b[2] for b in bx):.0f}–{max(b[3] for b in bx):.0f}mm", f"{min(b[4] for b in bx):g}–{max(b[5] for b in bx):g}mm"]
        return [k, p.desc, p.mat, f"{d[0]:g} × {d[1]:g} × {d[2]:g}mm", f"{p.box[0]:g}–{p.box[1]:g}mm", f"{p.box[2]:.0f}–{p.box[3]:.0f}mm", f"{p.box[4]:g}–{p.box[5]:g}mm"]
    rows, ens_de = [], {}
    for nom, desc, ids in ENSEMBLES:                       # lot D : groupé par ensemble, pas par caisson
        titre = f"§ {nom} : {desc}"; rows.append([titre] + [""] * 6); ens_de[titre] = nom
        for k in ids: rows.append(ligne(k)); ens_de[k] = nom
    out = table_pages("4.5", "Tableau des éléments", n, ["ID", "Désignation", "Matériau", "Dim. (emprise)", "X", "Y", "Z"], rows, [.08, .26, .17, .17, .10, .11, .11], fs=6.6, sub="Pièces regroupées par ensemble : matériau, dimensions et position", grp=lambda r: ens_de[r[0]])
    for i, pg in enumerate(out):
        for t in pg.texts:
            if t.get_text() in M.PIECES: lib.CTX["elem"][t.get_text()] = n + i
    return out

def evier_page(n):
    """4.6 : évier et robinet (D15 / D19, positions validées le 20/12) : dessus et coupe au droit du robinet"""
    from matplotlib.patches import Circle
    E = M.EVIER; R = E["robinet"]; kx0, kx1, ky0, ky1 = E["contour"]; cx0, cx1, cy0, cy1 = E["decoupe"]; rb = E["rainure"]
    pg = Page("Évier et robinet : position, découpe et rainure", "4.6", n, sub="Évier posé sur le plan : découpe sous le bac, rainure sous la paillasse")
    # ---- dessus
    a = pg.fig.add_axes((0.04, 0.13, 0.40, 0.75)); a.set_aspect("equal", adjustable="box")
    def rect(b, **k): a.add_patch(Rectangle((b[0], -b[3]), b[1] - b[0], b[3] - b[2], **k))
    rect(M.PIECES["PT"].box, fc="#8d9096", ec="#222", lw=0.6, zorder=2)
    for k in ("L7", "Tv4", "FRIGO"):
        rect(M.PIECES[k].box, fc="none", ec="#000", lw=0.7, ls=(0, (3, 2)), zorder=6)
    a.add_patch(Rectangle((kx0, -ky1), kx1 - kx0, ky1 - ky0, fc="#e6e6e6", ec="#000", lw=0.9, zorder=4))
    a.add_patch(Rectangle((cx0, -cy1), cx1 - cx0, cy1 - cy0, fc="white", ec="#000", lw=1.3, zorder=5))
    e = 8                                   # largeur de rainure dessinée : schématique, la cote réelle est à relever
    for r in ((cx0, -rb["y"][1], e, rb["y"][1] - rb["y"][0]), (cx1 - e, -rb["y"][1], e, rb["y"][1] - rb["y"][0]), (cx0, -rb["y"][1], cx1 - cx0, e)):
        a.add_patch(Rectangle(r[:2], r[2], r[3], fc="#bbb", ec="#000", lw=0.6, hatch="....", zorder=5))
    a.add_patch(Circle((R["x"], -R["y"]), R["socle_max"] / 2, fc="white", ec="#000", lw=0.9, zorder=6))
    a.add_patch(Circle((R["x"], -R["y"]), R["percage"] / 2, fc="#bbb", ec="#000", lw=0.6, hatch="////", zorder=7))
    pg.text(a, (cx0 + cx1) / 2, -(cy0 + cy1) / 2, "bac : découpe traversante", ha="center", va="center", fontsize=6.4, zorder=8)
    pg.text(a, (cx0 + cx1) / 2, -(rb["y"][0] + rb["y"][1]) / 2, "paillasse : à plat sur le plan\nrainure en U (largeur non à l'échelle)", ha="center", va="center", fontsize=6.0, zorder=8, bbox=dict(fc="#e6e6e6", ec="none", pad=1))
    xs = [0, 45, 75, kx0, cx0, cx1, kx1, M.PIECES["Tv4"].box[0], 600]
    segs = [(0, R["x"], -ky1), (kx1, 600, -ky1), (cx0, cx1, -ky1), (kx0, kx1, -ky1), (0, 600, -ky1)]
    for i, sg in enumerate(sorted(segs, key=lambda q: q[1] - q[0])): lib.cotes(pg, a, [sg], 100 - 24 * i, 1, minlen=10, fs=5.4)
    fr = M.PIECES["FRIGO"].box
    lib.cotes(pg, a, [(-M.PIECES["PT"].box[2], -ky0, 600), (-cy1, -cy0, 600), (-ky1, -ky0, 600), (-rb["y"][1], -rb["y"][0], 600), (-cy1, -fr[2], 600)], 625, 24, horiz=False, minlen=10, maxrows=5, fs=5.4)
    lib.positions(a, xs, [-ky1, -rb["y"][1], -fr[2], -cy0, -cy1, -ky0, -M.PIECES["PT"].box[2], -R["y"]], fy=FMT_Y, tol=30, tolx=30, rot=90)
    a.set_xlim(-230, 800); a.set_ylim(-30, 1000)
    pg.text(a, 0.5, 1.02, "vue de dessus (cloison SDB en haut) ; en tirets : L7, Tv4 et frigo sous le plan", transform=a.transAxes, ha="center", fontsize=7, weight="bold")
    items = [("PT", (585, 700)), ("L7", (22, 520)), ("Tv4", (586, 220)), ("FRIGO", (330, 250)), ("EVIER", (kx0 + 6, 300)), ("ROBINET", (R["x"], -R["y"]))]
    lib.side_labels(pg, a, items, xl=-100)
    pg.triad(a, None, [(1, 0, "X"), (0, 1, "−Y")], 0, cote="gauche")
    # ---- coupe au droit du robinet (plan Y = axe du bac)
    b = pg.fig.add_axes((0.47, 0.13, 0.32, 0.75)); b.set_aspect("equal", adjustable="box")
    yc = R["y"]
    for k, bx in lib.cut_rects(1, yc):
        b.add_patch(Rectangle((bx[0], bx[4]), bx[1] - bx[0], bx[5] - bx[4], fc=M.GROUPES[M.PIECES[k].grp][0], ec="#000", lw=0.7, hatch="////", zorder=3))
    z0, z1 = E["bac_z"]
    b.add_patch(Rectangle((cx0, z0), cx1 - cx0, 900 - z0, fc="white", ec="#000", lw=1.0, zorder=4))
    b.plot([kx0, kx1], [900, 900], color="#000", lw=2.0, zorder=5)
    b.add_patch(Rectangle((R["x"] - 12, 900), 24, R["hauteur"], fc="white", ec="#000", lw=0.8, zorder=5))
    b.plot([0, 0], [540, 1700], color="#000", lw=1.6, zorder=4)
    zf = M.FENETRES["Fen-C"][2]
    b.plot([0, 420], [zf, zf + 0.84 * 420], color="#3b8aa3", lw=1.0, ls=(0, (4, 2)), zorder=4)
    b.plot([0, 420], [900 + 302, 900 + 302 + 0.84 * 420], color="#444", lw=0.7, ls=":", zorder=4)
    b.add_patch(Rectangle((-110, zf), 110, M.FENETRES["Fen-C"][3] - zf, fc=lib.BLEU, ec="#3b8aa3", lw=0.6, zorder=2))
    pg.label(b, "ouvrant de Fen-C à 50°", (330, zf + 0.84 * 330), (470, 1540), fs=6.2)
    pg.label(b, "limite du robinet : h ≤ 302 + 0,84·x", (250, 900 + 302 + 0.84 * 250), (470, 1400), fs=6.2)
    pg.label(b, "robinet (enveloppe 300, bec non dessiné)", (R["x"], 1100), (330, 1190), fs=6.2)
    pg.label(b, "bac : dessous ≈ Z 650", ((cx0 + cx1) / 2, z0 + 40), (335, 715), fs=6.2)
    pg.label(b, "mur (X = 0)", (0, 1650), (90, 1660), fs=6.2)
    for i, sg in enumerate(sorted([(0, R["x"], 882), (kx1, 600, 882), (cx0, cx1, 882), (kx0, kx1, 882)], key=lambda q: q[1] - q[0])): lib.cotes(pg, b, [sg], 622 - 22 * i, 1, minlen=10, fs=5.4)
    dim(pg, b, (640, z0), (640, 900), 0, f"{E['bac_profondeur']}", fs=5.8, horiz=False)
    dim(pg, b, (150, 900), (150, 900 + R["hauteur"]), 0, f"{R['hauteur']}", fs=5.8, horiz=False)
    dim(pg, b, (-60, 900), (-60, zf), 0, f"{zf - 900:g}", fs=5.8, horiz=False)
    b.set_xlim(-130, 700); b.set_ylim(510, 1700)
    b.set_xticks([0, 75, 122, 548, 600]); b.set_yticks([650, 882, 900, 1222]); b.tick_params(labelsize=5.4)
    b.set_xlabel("X (mm)", fontsize=6.5); b.set_ylabel("Z (mm)", fontsize=6.5)
    pg.text(b, 0.5, 1.02, f"coupe à Y = {yc:g} (axe du bac et du robinet)", transform=b.transAxes, ha="center", fontsize=7, weight="bold")
    pg.triad(b, None, [(1, 0, "X"), (0, 1, "Z")], 0)
    ent = [("PT", M.PIECES["PT"].desc), ("L7", M.PIECES["L7"].desc), ("Tv4", M.PIECES["Tv4"].desc), ("FRIGO", "Frigo Beldeko 595 × 545 × 818mm"),
           ("EVIER", "Évier 757 × 450mm, bac 437 / paillasse 320"), ("ROBINET", "Robinet, 300mm de haut")]
    lib.legend(pg, (0.80, 0.34, 0.19, 0.54), ent, "4.6", n, note="rainure : largeur et profondeur à relever", xn=0.34)
    pg.note("INFO", "Évier à 40mm de la cloison SDB et à 40mm du chant avant du plan. Découpe du bac : contour moins 12mm par côté (appui du rebord). Cotes de découpe et de rainure : chapitre 5.")
    return pg

@chap("4.6", "Plan de travail", late=True)
def c46(n):
    pg = Page("Plan de travail et ses appuis : dessus et vue EST", "4.6", n, sub="Plan de travail, appuis et jeu au-dessus du frigo")
    seen = []
    def pointilles(a, k, r):
        a.add_patch(Rectangle((r[0], r[2]), r[1] - r[0], r[3] - r[2], fc="none", ec="#000", lw=0.7, ls=(0, (3, 2)), zorder=6))
    a = pg.fig.add_axes((0.045, 0.13, 0.27, 0.75)); a.set_aspect("equal", adjustable="box")
    lib.draw_dessus(pg, a)
    ticks(a, list(range(0, 801, 200)), list(range(-400, 1101, 200)), "X (mm)", "Y (mm) : mezzanine en haut", yfmt=FMT_Y)
    pg.text(a, 0.5, 1.02, "vue de dessus", transform=a.transAxes, ha="center", fontsize=7.5, weight="bold")
    items = []
    for k in ("PT", "PTa", "L7", "Tv4", "Tv6", "AP2", "FRIGO", "Ta14", "J8"):
        x0, x1, y0, y1, *_ = M.PIECES[k].box; p = lib.visible("DESSUS", k)
        if p is None:
            r = (x0, x1, max(-y1, -400), min(-y0, 1100)); pointilles(a, k, r); p = ((r[0] + r[1]) / 2, r[2] + (r[3] - r[2]) * 0.3)
        items.append((k, p)); seen.append(k)
    Rd = lib.rects("DESSUS", ("PT", "PTa", "L7", "Tv4", "Tv6"))
    lib.cotes(pg, a, [(r[0], r[1], r[2]) for r in Rd.values()], -330, -35, minlen=40, maxrows=3, fs=5.4)
    lib.cotes(pg, a, [(max(r[2], -400), min(r[3], 1100), r[1]) for r in Rd.values()], 650, 45, horiz=False, minlen=40, maxrows=3, fs=5.4)
    lib.positions(a, [v for r in Rd.values() for v in r[:2]], [v for r in Rd.values() for v in r[2:]], fy=FMT_Y, tol=25, tolx=80, rot=0)
    lib.clip(a, (-100, 800), (-400, 1100), (230, 0))
    lib.side_labels(pg, a, items, xl=-160)
    b = pg.fig.add_axes((0.365, 0.13, 0.385, 0.75)); b.set_aspect("equal", adjustable="box")
    lib.draw_vue(pg, b, "EST", pieces=set(M.PIECES) - {"CT1", "CT2", "CT3"})
    ticks(b, list(range(-400, 1001, 200)), list(range(0, 1501, 250)), "Y (mm)", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    pg.text(b, 0.5, 1.02, "vue EST (salon à gauche, mezzanine à droite)", transform=b.transAxes, ha="center", fontsize=7.5, weight="bold")
    items = []
    for k in ("PT", "L7", "Tv4", "Tv6", "AP2", "FRIGO", "CL2"):
        h0, h1, z0, z1 = lib.box_rect("EST", M.PIECES[k].box); h0, h1 = max(h0, -400), min(h1, 1000); p = lib.visible("EST", k)
        if p is None: pointilles(b, k, (h0, h1, z0, z1))
        items.append((k, ((h0 + h1) / 2, (z0 + z1) / 2) if p is None or not -400 < p[0] < 1000 else p)); seen.append(k)
    Re = lib.rects("EST", ("PT", "L7", "Tv4", "FRIGO", "CL2"))
    lib.cotes(pg, b, [(max(Re[k][0], -400), min(Re[k][1], 1000), 900) for k in ("PT", "L7", "Tv4", "FRIGO")], 1250, 45, minlen=40, maxrows=3, fs=5.4)
    lib.cotes(pg, b, [(Re[k][2], Re[k][3], Re[k][1]) for k in ("FRIGO", "CL2")], 420, 45, horiz=False, minlen=40, maxrows=2, fs=5.4)
    lib.positions(b, [v for r in Re.values() for v in (max(r[0], -400), min(r[1], 1000))], [0] + [v for r in Re.values() for v in r[2:]], tol=45, tolx=85, fx=lambda v: f"{-v:g}", rot=0)
    lib.clip(b, (-400, 1000), (-60, 1500), (0, 320))
    lib.side_labels(pg, b, items, xr=1070)
    ent = [(k, M.PIECES[k].desc) for k in M.PIECES if k in seen]
    lib.legend(pg, (0.765, 0.36, 0.22, 0.52), ent, "4.6", n, note="contour en tirets : pièce cachée")
    pg.triad(a, None, [(1, 0, "X"), (0, 1, "−Y")], 0, cote="gauche")
    pg.triad(b, None, [(-1, 0, "Y"), (0, 1, "Z")], 0)
    pg.ast("4.6"); pg.note("ATTENTION", "Au-dessus du frigo : jeu 64mm sous le plan, 19mm sous Tv4 (sur chant 27×45) ; Tv4 repose côté escalier sur le pied AP2 (visible, Y 250–300) ; descente de charges de J8/J9 et flèche de Tv4 à vérifier (V16, V17).")
    rows = []
    for k in ("PT", "PTa", "L7", "Tv4", "Tv6", "AP2", "Ta14", "FRIGO"):
        p = M.PIECES[k]; d = dims3(k); rows.append([k, p.desc, p.mat, f"{d[0]:g} × {d[1]:g} × {d[2]:g}mm", p.role])
    E = M.EVIER; R = E["robinet"]
    rows += [["EVIER", "Évier (bac + paillasse), posé sur le plan", "—", f"{E['contour'][3] - E['contour'][2]:g} × {E['contour'][1] - E['contour'][0]:g} × {E['bac_profondeur']:g}mm", "Bac côté cloison SDB, paillasse côté frigo ; hors liste des pièces"],
             ["ROBINET", "Robinet col de cygne", "—", f"ø{R['percage']:g} × {R['hauteur']:g}mm de haut", "Sur le plan, entre l'évier et le mur"]]
    rows += [["Tv5", "Reprise sous J8/J9", "à définir", "—", "non géométrisée (V16)"], ["AP1", "Appui côté évier", "à définir", "—", "non géométrisée (V16, V17, KC5)"]]
    pe = evier_page(n + 1)
    tp = table_pages("4.6", "Plan de travail : pièces et appuis", n + 2, ["ID", "Désignation", "Matériau", "Dimensions", "Rôle"], rows, [.07, .24, .20, .17, .32], fs=7, sub="Dimensions et rôle de chaque pièce du plan")
    for i, g in enumerate(tp):
        for t in g.texts:
            if t.get_text() in ("EVIER", "ROBINET"): lib.CTX["elem"][t.get_text()] = n + 2 + i
    return [pg, pe] + tp

@chap("4.7", "Meuble cuisine (OUVERT)")
def c47(n):
    zones = [["Escalier", "223 → 300mm", "Tv6 sur CL2 ; pied AP2 sous Tv4 (interstice 250 → 300) ; J8, J9, E3-E5, M4, PTa au-dessus", "aucune"],
             ["Frigo", "−345 → 250mm", "frigo Beldeko 595 × 545 × 818mm, jeu 64mm sous le plan, 19mm sous Tv4 (sur chant)", "Fen-C dès Y −200"],
             ["Meuble / évier", "−920 → −350mm (570mm)", "libre de Z 0 à 882 ; cavité vide derrière, MC2 en bout ; bac de l'évier de Z 650 à 882 (Y −868 → −455)", "Fen-C, appui Z 1222"]]
    kc = [["KC1", "TRANCHÉ 17/12, positions validées 20/12 — évier 757 × 450 acheté, bac de 437 côté cloison SDB (jeu 40), paillasse de 320 côté frigo ; découpe sous le bac seulement, rainure sous la paillasse ; voir 4.6"],
          ["KC2", "TRANCHÉ 17/12 — Fen-C ouvrante limitée à 50°, sans tablette ni store ; robinet col de cygne à vérifier avant achat (V26)"],
          ["KC3", "TRANCHÉ 18/12 — structure A : cadre sapin et chutes, autoportant, bas et côté cloison libres ; pieds AP1, AP3 et pied arrière à géométriser"],
          ["KC4", "TRANCHÉ 18/12 — façade à deux portes (ni tiroirs ni ouvert) ; charnières à choisir (aucune en stock)"], ["KC5", "AP1 : position (niche de 600mm du frigo : Y −350)"],
          ["KC6", "Crédence : matériau, hauteur, étanchéité"], ["KC7", "TRANCHÉ 17/12 — eau et évacuation par le bas de la cloison SDB (double paroi de 50, CP 5, renforts non repérés) ; plomberie et électricité hors dossier"]]
    p1 = table_pages("4.7", "Meuble cuisine : zones sous le plan (rien n'est décidé ni dessiné)", n, ["Zone", "Y", "Sous le plan", "Fenêtre au-dessus"], zones, [.14, .16, .50, .20], fs=7.5, ast="4.7", sub="Trois zones sous le plan de travail")
    p2 = table_pages("4.7", "Meuble cuisine : décisions attendues (KC1 à KC7)", n + 1, ["Réf.", "Question à Henri"], kc, [.08, .92], fs=7.5, sub="Décisions attendues avant de dessiner le meuble",
                     note=("INFO", "Direction proposée : meuble autoportant (cadre sapin 27×45 et chutes de CP 18mm), L7 en traverse arrière, plan collé D3 et vissé par le dessous."))
    return p1 + p2

# ------------------------------------------------------------------ chapitre 5 : débit et calepinage
KERF = 4
FORMATS = {"CP Twin Okoumé CTBX 18": (2500, 1220)}; DEFAULT_FMT = (2500, 1220)

def panel_pieces():
    out = collections.defaultdict(list)
    for k, p in M.PIECES.items():
        if not (p.mat.startswith("CP") or p.mat in ("P9", "P6")): continue
        if k == "PTa" or k in ZONES: continue
        if k in M.OBLIQUES:
            xs = [x for x, y in iso.piece_poly(k)]; ys = [y for x, y in iso.piece_poly(k)]
            d = sorted((max(xs) - min(xs), max(ys) - min(ys), p.box[5] - p.box[4]), reverse=True)
        elif k == "PT":
            d = sorted((600, 1220, 18), reverse=True)           # PT + PTa en une seule pièce en L (emprise)
        else: d = dims3(k)
        out[p.mat].append((k if k != "PT" else "PT+PTa", d[0], d[1]))
    for k, mat, desc, (a, b, c) in M.tiroirs():
        out["CP 12" if mat == "CP 12 (hyp.)" else mat].append((k, max(a, b), min(a, b)))
    return out

def shelf(pieces, fmt):
    """rangées : tri par largeur décroissante ; retourne liste de panneaux [(k,x,y,L,W)] et pièces trop grandes"""
    Lp, Wp = fmt; panels = []; big = []
    cur = None
    for k, L, W in sorted(pieces, key=lambda t: (-t[2], -t[1])):
        if L > Lp or W > Wp: big.append(k); continue
        placed = False
        for pn in panels:
            for row in pn["rows"]:
                if W <= row["h"] and row["x"] + L <= Lp:
                    pn["items"].append((k, row["x"], row["y"], L, W)); row["x"] += L + KERF; placed = True; break
            if placed: break
            if pn["y"] + W <= Wp:
                row = {"y": pn["y"], "h": W, "x": 0}; pn["rows"].append(row); pn["y"] += W + KERF
                pn["items"].append((k, 0, row["y"], L, W)); row["x"] = L + KERF; placed = True; break
        if not placed:
            pn = {"rows": [], "items": [], "y": 0}; row = {"y": 0, "h": W, "x": L + KERF}; pn["rows"].append(row); pn["y"] = W + KERF
            pn["items"].append((k, 0, 0, L, W)); panels.append(pn)
    return panels, big

def tasseaux():
    g = collections.defaultdict(list)
    for k, p in M.PIECES.items():
        if not p.mat.startswith("Sapin"): continue
        d = dims3(k); sec = f"{max(d[2], d[1]):g}×{min(d[2], d[1]):g}" if False else None
        a_, b_ = sorted((d[1], d[2]), reverse=True)
        sect = {(27, 45): "27×45", (45, 27): "27×45", (30, 27): "27×30", (27, 27): "27×27", (84, 27): "27×84", (70, 27): "27×70", (18, 18): "18×18"}.get((round(a_), round(b_)), f"{b_:g}×{a_:g}")
        g[sect].append((k, d[0]))
    return g

def ffd(items, L=2400):
    bars = []
    for k, l in sorted(items, key=lambda t: -t[1]):
        for b in bars:
            if b["used"] + l + KERF <= L: b["items"].append((k, l)); b["used"] += l + KERF; break
        else: bars.append({"items": [(k, l)], "used": l + KERF})
    return bars

@chap("5.1", "Récapitulatif du débit")
def c51(n):
    rows = []
    for mat, items in panel_pieces().items():
        fmt = FORMATS.get(mat, DEFAULT_FMT); panels, big = shelf(items, fmt)
        surf = sum(L * W for k, L, W in items) / 1e6; tot = len(panels) * fmt[0] * fmt[1] / 1e6
        rows.append([mat, f"{fmt[0]} × {fmt[1]}mm", len(items), f"{surf:.2f} m²", len(panels), f"{tot - surf:.2f} m² ({(tot - surf) / tot * 100:.0f} %)" if tot else "", ", ".join(big)])
    t1 = table_pages("5.1", "Débit : panneaux (trait de scie 4mm)", n, ["Panneau", "Format", "Pièces", "Surface", "Panneaux", "Chute", "Trop grandes"], rows, [.20, .12, .08, .11, .10, .22, .17], fs=7.2, sub="Nombre de panneaux et chutes par matériau")
    rows2 = []
    for sect, items in tasseaux().items():
        bars = ffd(items); tl = sum(l for k, l in items) / 1000
        rows2.append([f"Sapin {sect}", len(items), f"{tl:.2f} m", len(bars), f"{len(bars) * 2.4 - tl:.2f} m"])
    rows2 += [["Platines acier 40×3", 2, "0,5 m", "1 bande de 500mm", "—"]]
    t2 = table_pages("5.1", "Débit : tasseaux (barres de 2400mm, trait de scie 4mm)", n + len(t1), ["Section", "Pièces", "Longueur utile", "Barres", "Chute"], rows2, [.30, .12, .22, .18, .18], fs=7.2, sub="Barres de sapin nécessaires par section")
    tot = collections.Counter()
    for r, v, q, e, c, nt in M.FIXATIONS: tot[v] += q
    rows3 = [[v, q] for v, q in tot.items()] + [["Colle D3, colle PU, silicone", "selon besoin"], ["Coulisses 500mm (25 kg)", "3 paires"]]
    t3 = table_pages("5.1", "Fournitures indicatives", n + len(t1) + len(t2), ["Fourniture", "Quantité"], rows3, [.6, .4], fs=7.2, sub="Vis, colles et accessoires à prévoir",
                     note=("CONSEIL", "Plan : panneau LM réf. 65508716 (2500 × 1220 × 18) ; le reste est réservé à deux autres plans hors escalier (500 × 760 et 450 × 1000), chute ≈ 1,5 m². Autres panneaux 2500 × 1220mm supposés : à adapter au stock réel."))
    E = M.EVIER; R = E["robinet"]; kx0, kx1, ky0, ky1 = E["contour"]; cx0, cx1, cy0, cy1 = E["decoupe"]; rb = E["rainure"]
    pt = M.PIECES["PT"].box
    rows4 = [["Évier (contour, repère)", f"X {kx0:g} → {kx1:g} ; Y {ky0:g} → {ky1:g}", f"{kx1 - kx0:g} × {ky1 - ky0:g}mm", f"jeu {ky0 - pt[2]:g}mm avec la cloison SDB (Y {pt[2]:g}), {pt[1] - kx1:g}mm avec le chant avant du plan"],
             ["Découpe du bac (traversante)", f"X {cx0:g} → {cx1:g} ; Y {cy0:g} → {cy1:g}", f"{cx1 - cx0:g} × {cy1 - cy0:g}mm", f"contour moins {E['appui']}mm par côté ; angles : rayon à relever ; {pt[1] - cx1:g}mm du chant avant"],
             ["Rainure de la paillasse (en U, 3 côtés)", f"X {rb['x'][0]:g} et {rb['x'][1]:g} ; Y {rb['y'][0]:g} → {rb['y'][1]:g}", f"{rb['y'][1] - rb['y'][0]:g}mm de long", f"bord extérieur sur la ligne de découpe ; largeur : {rb['largeur']} ; profondeur : {rb['profondeur']}"],
             ["Perçage du robinet", f"X {R['x']:g} ; Y {R['y']:g}", f"ø{R['percage']:g}mm", f"axe du bac ; socle ≤ ø{R['socle_max']:g}, fixation sous le plan ≤ ø{R['dessous_max']:g} (L7 à X {M.PIECES['L7'].box[1]:g})"]]
    t4 = table_pages("5.1", f"Découpes dans le plan de travail ({M.PIECES['PT'].mat})", n + len(t1) + len(t2) + len(t3), ["Découpe", "Position (repère du modèle)", "Dimensions", "Remarques"], rows4, [.22, .26, .14, .38], fs=7.2,
                     sub="Évier et robinet : à tracer depuis la face de la cloison SDB et le chant avant du plan",
                     note=("ATTENTION", "Imprégner à cœur les chants de la découpe, de la rainure et du perçage avant la pose de l'évier (V19) ; silicone sous le rebord."))
    return t1 + t2 + t3 + t4

@chap("5.2", "Calepinage des panneaux")
def c52(n):
    pages = []; blocks = []
    for mat, items in panel_pieces().items():
        fmt = FORMATS.get(mat, DEFAULT_FMT); panels, big = shelf(items, fmt)
        for i, pn in enumerate(panels): blocks.append((mat, fmt, i + 1, len(panels), pn))
    for j in range(0, len(blocks), 2):
        pg = Page("Calepinage des panneaux", "5.2", n + j // 2, sub="Placement des pièces sur chaque panneau")
        for i, (mat, fmt, idx, tot, pn) in enumerate(blocks[j:j + 2]):
            a = pg.fig.add_axes((0.05, 0.50 - i * 0.37, 0.90, 0.34)) if False else pg.fig.add_axes((0.05, 0.13 + (1 - i) * 0.375, 0.90, 0.33))
            a.set_xlim(-50, fmt[0] + 50); a.set_ylim(fmt[1] + 60, -80); a.set_aspect("equal", adjustable="box"); a.axis("off")
            a.add_patch(Rectangle((0, 0), fmt[0], fmt[1], fc="white", ec="#222", lw=0.8))
            for k, x, y, L, W in pn["items"]:
                hyp = "(hyp" in mat or (k[:1] == "T" and "-" in k)
                if k == "J6":                              # contour réel en gradins dans son emprise
                    bx = [M.PIECES[j].box for j in JOUE]; z0 = min(b[4] for b in bx); y0 = min(b[2] for b in bx)
                    a.add_patch(Rectangle((x, y), L, W, fc="none", ec="#999", lw=0.4, ls=":"))
                    Z = sorted({b[i] for b in bx for i in (4, 5)}); haut, bas = [], []
                    for za, zb in zip(Z, Z[1:]):
                        act = [b for b in bx if b[4] <= za and b[5] >= zb]
                        lo, hi = min(b[2] for b in act) - y0, max(b[3] for b in act) - y0
                        bas += [(x + za - z0, y + lo), (x + zb - z0, y + lo)]; haut += [(x + za - z0, y + hi), (x + zb - z0, y + hi)]
                    a.add_patch(Polygon(bas + haut[::-1], fc="#e6e6e6", ec="#333", lw=0.7))
                    pg.text(a, x + L * 0.72, y + W * 0.3, f"J6 en gradins (emprise {L:g}×{W:g})", fontsize=5.6, ha="center", va="center")
                    continue
                a.add_patch(Rectangle((x, y), L, W, fc="#e6e6e6", ec="#333", lw=0.5, hatch="//" if hyp else None))
                if L > 160 and W > 70: pg.text(a, x + L / 2, y + W / 2, f"{k}\n{L:g}×{W:g}", fontsize=5.6, ha="center", va="center")
            petites = [f"{k} {L:g}×{W:g}mm" for k, x, y, L, W in pn["items"] if not (L > 160 and W > 70) and k != "J6"]
            pg.text(a, 0, -50, f"{mat} — {fmt[0]} × {fmt[1]}mm — panneau {idx}/{tot}" + (f"   (bandes étroites : {' ; '.join(petites)})" if petites else ""), fontsize=7.5, weight="bold", va="center")
        pages.append(pg)
    return pages

@chap("5.3", "Calepinage des tasseaux")
def c53(n):
    blocks = []
    for sect, items in tasseaux().items():
        for i, b in enumerate(ffd(items)): blocks.append((sect, i + 1, b))
    per = 9; pages = []
    for j in range(0, len(blocks), per):
        pg = Page("Calepinage des tasseaux (barres de 2400mm)", "5.3", n + j // per, sub="Découpe des tasseaux dans les barres")
        a = pg.fig.add_axes((0.04, 0.13, 0.92, 0.77)); a.set_xlim(-60, 2480); a.set_ylim(per + 0.5, -0.5); a.axis("off")
        for i, (sect, idx, b) in enumerate(blocks[j:j + per]):
            a.add_patch(Rectangle((0, i), 2400, 0.7, fc="white", ec="#222", lw=0.7)); x = 0
            for k, l in b["items"]:
                a.add_patch(Rectangle((x, i), l, 0.7, fc="#d9d9d9", ec="#333", lw=0.5))
                if l > 120: pg.text(a, x + l / 2, i + 0.35, f"{k} {l:g}", fontsize=5.5, ha="center", va="center")
                x += l + KERF
            pg.text(a, 0, i - 0.1, f"Sapin {sect} — barre {idx}", fontsize=6.5, va="bottom")
        pages.append(pg)
    return pages

# ------------------------------------------------------------------ chapitre 6, 7
PHASES = [("0", "Repérage", "Repérer V1, V3, TR2, TR3, MC1 et MC2 sur la membrane (cotes depuis le nez et le plancher) ; trous tests Ø2mm ; tracer le nez oblique sur le plancher de la mezzanine."),
          ("1", "Mur", "Bande de joint ; FM1 à FM3 (F1 à F13) ; Tm6 (F14, F15)."),
          ("2", "Sol", "Lisses LM, L1 à L5 ; plancher PS."),
          ("3", "Volée 1", "C1 à C4 à blanc ; contrôle de rigidité (V4) avant le collage définitif de M1 à M4."),
          ("4", "Plan de travail et colonnes", "CL2 d'abord, étayée (tasseaux de chantier au sol et sur FM2 ; étai retiré quand Tv6 est collée et vissée et que PT est posée et vissée), puis L7 (avant frigo et plan), Tv6 sur CL2, AP1, pied AP2 puis Tv4 (après M4, bute sur Ta14), Tv5, puis PT ; évier découpé, chants imprégnés et finition AVANT la pose ; contrôle du jeu au-dessus du frigo ; puis C5-C6, puis C7-C8 (contrôle de rigidité avant de coller les étagères au mur)."),
          ("5", "Nez", "M8, TQ1, platines."),
          ("6", "Finitions", "Porte PP, tringle, coulisses, silicone ; lambris après l'escalier ; contrôle final : pousser latéralement le haut de la volée 2, aucun jeu à hauteur de FM1/FM2.")]
@chap("6", "Mise en œuvre")
def c6(n):
    rows = [["☐ " + a, b, c] for a, b, c in PHASES]
    p1 = table_pages("6", "Ordre de pose (phases 0 à 6)", n, ["Phase", "Étape", "Contenu"], rows, [.08, .20, .72], fs=7.5, ast="6", sub="Sept phases, du repérage aux finitions")
    tips = [["À sec d'abord", "assembler à blanc avant tout collage"], ["Repérer tout", "cotes depuis le nez Y = 0 et le plancher Z = 0"],
            ["Membrane", "ne jamais ouvrir le pare-vapeur : bande de joint + patch sous chaque tête de vis"], ["Pré-percer", "avant-trous, jamais de vis dans un chant"],
            ["Nez oblique", "tracer le nez oblique sur le plancher de la mezzanine avant de couper M8 et E3-E5"], ["Frigo et plan", "L7 se visse avant le frigo ; jeu de 19mm sous Tv4 (sur chant), pieds du frigo au plus bas (818)"],
            ["Colle", "D3 pour les assemblages bois ; PU pour l'avancée PTa"], ["Points à valider", "V22 (finition du plan), V15 (garde-corps) : à voir plus tard"]]
    p2 = table_pages("6", "Conseils de chantier", n + len(p1), ["Thème", "Conseil"], tips, [.2, .8], fs=7.5, sub="Rappels pour le chantier")
    return p1 + p2

def _short(s, n=300):
    s = s.replace("**", "").strip()
    if len(s) <= n: return s
    cut = s[:n]; i = max(cut.rfind(". "), cut.rfind("; "))
    return (cut[:i + 1] if i > n * 0.5 else cut.rstrip()) + " …"
@chap("7", "Vigilances V1 à V26", late=True)
def c7(n):
    V = json.load(open(os.path.join(os.path.dirname(__file__), "..", "model", "vigilances.json"), encoding="utf-8"))
    rows = []
    for v in V:
        ref = M.ANCRES.get(v["code"]); g = CTX["pages"].get(ref); pg_ = lib.folio(g, n) if g else "?"
        rows.append([v["code"], v["titre"], v["texte"].replace("**", ""), v["statut"], pg_])
    return table_pages("7", "Points de vigilance", n, ["Réf.", "Sujet", "Texte intégral", "Statut", "Astérisque"], rows, [.05, .14, .64, .09, .08], fs=6.6, ratio=0.90, sub="Texte, statut et page de chaque astérisque",
                       note=("INFO", "Chaque repère *Vn apparaît une seule fois dans le dossier ; la dernière colonne donne sa page."))
