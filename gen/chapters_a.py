"""Chapitres : couverture, sommaire, lecture, 1 (ouvrage), 2 (support), 3 (fixation)."""
import math
import lib, iso
from lib import M, Page, Rectangle, Polygon, plt, auto_label, dim, ticks, CTX
from reg import chap

KEYS_ESC = [k for k in M.PIECES if k not in M.ENVIRONNEMENT[1:]]        # FRIGO gardé, enveloppes CT retirées
FMT_Y = lambda v: f"{-v:g}"

# ------------------------------------------------------------------ couverture, sommaire, lecture
class Plain(Page):
    def __init__(self):
        self.fig = plt.figure(figsize=(lib.W, lib.H)); self.texts = []; self.titre = ""

@chap("0c", "Couverture")
def cover(n):
    pg = Plain(); f = pg.fig; f.patch.set_facecolor("#f6f1e6")
    f.text(0.06, 0.78, "E S C A L I E R", fontsize=30, weight="bold", color="#222")
    f.text(0.06, 0.70, "T I N Y", fontsize=30, weight="bold", color="#222")
    f.patches.append(Rectangle((0.06, 0.675), 0.2, 0.004, transform=f.transFigure, fc=lib.GOLD, ec="none"))
    f.text(0.06, 0.63, "Étude complète — plan A850", fontsize=13, color="#444")
    for i, (a, b) in enumerate((("Ouvrage", "escalier le long du mur gauche vers la mezzanine"), ("Dimensions", "L 850 × P 1250 × H 2030 (mm)"),
                                ("Contenu", "plans, fixation, éléments, débit, mise en œuvre"), ("Édition", f"version {M.VERSION}"))):
        f.text(0.06, 0.52 - i * 0.05, a, fontsize=8, weight="bold", color=lib.GOLD); f.text(0.16, 0.52 - i * 0.05, b, fontsize=8, color="#333")
    a = f.add_axes((0.34, 0.06, 0.64, 0.88)); a.set_aspect("equal"); a.axis("off")
    iso.draw_iso(pg, a, "SE", keys=KEYS_ESC, color_mode="bois", ossature=True, fenetres=True)
    iso.triad_iso(pg, a, "SE", (a.get_xlim()[0] + 220, a.get_ylim()[0] + 250), 250)
    return [pg]

@chap("0s", "Sommaire", late=True)
def sommaire(n):
    from reg import CH
    pg = Page("Sommaire", "", n, sub="Chapitres et pages"); a = pg.ax(equal=False); a.set_xlim(0, 1); a.set_ylim(0, 1)
    items = [(r, t) for r, (t, fn, _) in CH.items() if fn and r not in ("0c",)]
    CHAP = {"1": "L'ouvrage", "2": "Support", "3": "Fixation", "4": "Éléments", "5": "Débit et calepinage"}
    hs, ls, gap = 0.032, 0.0245, 0.007          # pas : titre de chapitre, section, espace entre chapitres
    y, last = 0.985, None
    def chapitre(ref, titre, p):                 # niveau 1 : numéro doré, titre en capitales grasses, filet doré
        nonlocal y
        y -= gap
        pg.text(a, 0.0, y, ref, fontsize=10, weight="bold", va="center", color=lib.GOLD)
        pg.text(a, 0.045, y, titre.upper(), fontsize=9.5, weight="bold", va="center")
        pg.text(a, 1.0, y, str(p), fontsize=9.5, weight="bold", va="center", ha="right")
        a.plot([0, 1], [y - 0.0135, y - 0.0135], color=lib.GOLD, lw=0.8); y -= hs
    for r, t in items:
        p = CTX["pages"].get(r, ""); top = r.split(".")[0]
        if r.startswith("0"):                    # pages liminaires : sans numéro
            pg.text(a, 0.0, y, t, fontsize=8, weight="bold", va="center"); pg.text(a, 1.0, y, str(p), fontsize=8, va="center", ha="right")
            a.plot([0, 1], [y - 0.0115, y - 0.0115], color="#d4d4d0", lw=0.4); y -= ls; continue
        if "." not in r:                         # chapitre sans sous-section (6, 7, A)
            chapitre(r, t, p); last = top; continue
        if top != last: chapitre(top, CHAP.get(top, ""), p); last = top
        pg.text(a, 0.045, y, r, fontsize=7.5, weight="bold", va="center", color="#555")
        pg.text(a, 0.09, y, t, fontsize=8, va="center"); pg.text(a, 1.0, y, str(p), fontsize=8, va="center", ha="right")
        a.plot([0.045, 1], [y - 0.0115, y - 0.0115], color="#d4d4d0", lw=0.4); y -= ls
    return [pg]

@chap("0l", "Lecture du dossier")
def lecture(n):
    pg = Page("Lecture du dossier : repères et légende", "", n); a = pg.ax(equal=False); a.set_xlim(0, 1); a.set_ylim(0, 1)
    L = ["X : profondeur depuis le mur gauche, vers l'est.   Y : le long du mur, Y = 0 au nez de mezzanine AU MUR, croît vers le salon (sud) ;",
         "mezzanine et évier à Y < 0, paroi de la salle de bain à Y = −920.   Z : hauteur au-dessus du plancher fini (Z = 0).   Cotes en mm.",
         "Vue SUD : depuis le salon (horizontal X).  Vue EST : depuis l'entrée (horizontal −Y : salon à gauche, mezzanine à droite).",
         "Vue NORD : depuis la cuisine (horizontal −X : le mur est à droite).  Vue de DESSUS : depuis le plafond (vertical −Y : mezzanine en haut).",
         "Nez de mezzanine oblique : Y = 0,1348·X (7,68°).  Les identifiants ne sont jamais encadrés.",
         "Une astérisque *Vn est posée une seule fois dans le dossier : le chapitre 7 donne la page de chacune."]
    for i, s in enumerate(L): pg.text(a, 0.0, 0.97 - i * 0.045, s, fontsize=8, va="center")
    y = 0.64
    pg.text(a, 0.0, y + 0.04, "Légende des gris (groupes de pièces)", fontsize=9, weight="bold")
    names = {"M": "Marches", "J": "Joues", "CL": "Cloisons CL", "CM": "Contremarches / cloisons", "E": "Étagères", "CI": "Cloisons de niche",
             "FN": "Fonds", "T": "Façades de tiroir", "PP": "Porte", "PS": "Planchers", "L": "Lisses de sol", "LM": "Lisse murale",
             "Tv": "Traverses", "Tm": "Tasseau mural", "Ta": "Taquets", "FM": "Tasseaux de fixation murale", "TQ": "Tasseau sous M8",
             "PL": "Platines acier", "PT": "Plan de travail", "LL": "Lisse du plan", "ENV": "Environnement (frigo)"}
    shown = [g for g in M.GROUPES if g in names]
    for i, g in enumerate(shown):
        col, ix = i % 3, i // 3; x = col * 0.33; yy = y - ix * 0.045
        fc, h = M.GROUPES[g]
        a.add_patch(Rectangle((x, yy - 0.012), 0.04, 0.026, fc=fc, ec="#222", lw=0.4, hatch=h or None))
        pg.text(a, x + 0.05, yy, f"{g} — {names[g]}", fontsize=7, va="center")
    a.add_patch(Rectangle((0.0, 0.07), 0.04, 0.026, fc="#f28c28", ec="#a55a00", alpha=0.6)); pg.text(a, 0.05, 0.083, "Ossature du mur (orange)", fontsize=7, va="center")
    a.add_patch(Rectangle((0.33, 0.07), 0.04, 0.026, fc="#9ed9ea", ec="#3b8aa3", alpha=0.7)); pg.text(a, 0.38, 0.083, "Fenêtres Fen-C et Fen-S (bleu)", fontsize=7, va="center")
    pg.note("CONSEIL", "Ordre de lecture : 1 ouvrage, 2 support, 3 fixation, 4 éléments, 5 débit, 6 mise en œuvre, 7 vigilances.")
    return [pg]

# ------------------------------------------------------------------ chapitre 1
@chap("1.1", "Fiche de l'ouvrage")
def c11(n):
    pg = Page("Fiche de l'ouvrage", "1.1", n, sub="Caissons, chiffres clés et environnement")
    a = pg.fig.add_axes((0.04, 0.13, 0.50, 0.77)); a.set_xlim(0, 1); a.set_ylim(0, 1); a.axis("off")
    pg.sec(a, 0, 0.97, "Les 8 caissons")
    cols = ["Caisson", "h", "l", "p", "Contenu"]; xs = [0, .13, .24, .35, .46]
    a.add_patch(Rectangle((0, 0.88), 1, 0.05, fc="#222", ec="none"))
    for x, c in zip(xs, cols): pg.text(a, x + .01, 0.905, c, color="white", fontsize=7.5, va="center", weight="bold")
    for i, (c, h, l, p, t) in enumerate(M.CAISSONS):
        y = 0.88 - 0.05 * (i + 1)
        if i % 2 == 0: a.add_patch(Rectangle((0, y), 1, 0.05, fc=lib.ALT, ec="none"))
        a.plot([0, 1], [y, y], color="#b9b9b4", lw=0.4, solid_capstyle="butt")                 # filet sous chaque ligne
        for x, v in zip(xs, (c, lib.mm(h), lib.mm(l), lib.mm(p), t)): pg.text(a, x + .01, y + .025, v, fontsize=7, va="center")
    b = pg.fig.add_axes((0.58, 0.13, 0.38, 0.77)); b.set_xlim(0, 1); b.set_ylim(0, 1); b.axis("off")
    cles = [("Marches", "8 de 225mm"), ("Dernière contremarche", "230mm"), ("Largeur de l'escalier", "850mm"), ("Profondeur", "1250mm"),
            ("Plancher de la mezzanine", "Z 2030mm"), ("Rive au mur", "Z 1905mm"), ("Nez oblique au mur gauche", "920mm"),
            ("Nez oblique au mur droit", "1230mm (82,32°)"), ("Plafond au mur gauche", "Z 2775mm")]
    env = [("Frigo", "600 × 600 × 850mm"), ("Jeu latéral du frigo", "aucun"), ("Plan de travail", "CP Twin Okoumé 18mm"),
           ("Dessus du plan de travail", "Z 900mm"), ("Nez de la mezzanine", "S1"), ("Porte la mezzanine", "R1"),
           ("Modèle", f"{len(M.PIECES)} boîtes (82 sans PL1 et PL2)")]
    pg.sec(b, 0, 0.97, "Chiffres clés"); y = 0.915
    for k, v in cles: pg.kv(b, 0, y, k, v, xv=0.5); y -= 0.05
    y -= 0.04; pg.sec(b, 0, y, "Environnement"); y -= 0.055
    for k, v in env: pg.kv(b, 0, y, k, v, xv=0.5); y -= 0.05
    pg.ast("1.1"); pg.note("ATTENTION", "Cotes de la mezzanine lues sur photo (V8) ; platines saillantes (V5) ; plan de travail porteur (V14).")
    return [pg]

def persp(ref, cam, titre, n):
    pg = Page(titre, ref, n); a = pg.ax()
    iso.draw_iso(pg, a, cam, keys=KEYS_ESC, ossature=True, fenetres=True)
    iso.triad_iso(pg, a, cam, (a.get_xlim()[0] + 250, a.get_ylim()[0] + 300), 280)
    pg.text(a, 0.5, 0.995, f"perspective {cam} (observateur au {'sud-est' if cam == 'SE' else 'nord-est'}) ; mur gauche et mezzanine en transparence", transform=a.transAxes, ha="center", fontsize=7)
    iso.label_ids(pg, a, cam, ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "PT", "FRIGO", "CL2", "T1", "L7", "PL1", "J7"])
    for k, (y0, y1, z0, z1) in M.FENETRES.items():
        auto_label(pg, a, k, iso.proj(cam, -1, (y0 + y1) / 2, z1 - 60), fs=6.5)
    return [pg]
@chap("1.2", "Perspective SE")
def c12(n): return persp("1.2", "SE", "Perspective SE", n)
@chap("1.3", "Perspective NE")
def c13(n): return persp("1.3", "NE", "Perspective NE", n)

def vue_page(ref, vue, titre, n, ossature=False, chain=True):
    pg = Page(titre, ref, n); a = pg.ax()
    lib.draw_vue(pg, a, vue, ossature=ossature)
    if vue == "SUD":
        a.set_xlim(-150, 2400); a.set_ylim(-250, 2200)
        ticks(a, list(range(0, 2400, 250)), list(range(0, 2001, 250)), "X (mm)", "Z (mm)")
        xs = [0, 450, 650, 850, 1050, 1250]
        for x0, x1 in zip(xs, xs[1:]): dim(pg, a, (x0, 0), (x1, 0), -110, f"{x1 - x0:g}")
        pg.triad(a, (1500, 300), [(1, 0, "X"), (0, 1, "Z")], 250)
    elif vue == "NORD":
        a.set_xlim(-2400, 150); a.set_ylim(-250, 2200)
        ticks(a, list(range(-2250, 1, 250)), list(range(0, 2001, 250)), "−X (mm) : mur à droite", "Z (mm)", xfmt=lambda v: f"{-v:g}")
        dim(pg, a, (-1250, 0), (0, 0), -110, "1250")
        pg.triad(a, (-1900, 300), [(-1, 0, "X"), (0, 1, "Z")], 250)
    else:
        a.set_xlim(-1100, 1100); a.set_ylim(-250, 2200)
        ticks(a, list(range(-1000, 1001, 250)), list(range(0, 2001, 250)), "Y (mm) : salon à gauche, mezzanine à droite", "Z (mm)", xfmt=lambda v: f"{-v:g}")
        ys = [850, 562.5, 375, 187.5, 0]
        for y0, y1 in zip(ys, ys[1:]): dim(pg, a, (-y0, 0), (-y1, 0), -110, f"{y0 - y1:g}")
        pg.triad(a, (700, 300), [(-1, 0, "Y"), (0, 1, "Z")], 250)
    if vue in ("SUD", "NORD"):
        dim(pg, a, (1330 if vue == "SUD" else -1330, 0), (1330 if vue == "SUD" else -1330, 1800), 60, "1800", horiz=False)
        dim(pg, a, (1330 if vue == "SUD" else -1330, 1800), (1330 if vue == "SUD" else -1330, 2030), 60, "230", horiz=False)
    pg.text(a, 0.5, 1.012, lib.VUES[vue]["title"], transform=a.transAxes, ha="center", fontsize=8)
    return pg

@chap("1.4", "Vue SUD")
def c14(n):
    pg = vue_page("1.4", "SUD", "Vue SUD — depuis le salon", n); a = pg.fig.axes[0]
    for k, pos in (("M1", (1150, 60)), ("M4", (550, 60)), ("M5", (225, 60)), ("M8", (225, 60)), ("PP", (240, 60)), ("T1", (640, 60)), ("PL1", (45, 60))):
        b = M.PIECES[k].box; auto_label(pg, a, k, ((b[0] + b[1]) / 2, (b[4] + b[5]) / 2), unit=70)
    pg.note("INFO", "Le mur gauche est vu par la tranche : les fenêtres n'apparaissent pas sur cette vue (voir vue EST, coupes D-D et E-E).")
    return [pg]
@chap("1.5", "Vue EST")
def c15(n):
    pg = vue_page("1.5", "EST", "Vue EST — depuis l'entrée", n, ossature=True); a = pg.fig.axes[0]
    nez = M.pi(450, 0); bout = max(y for _, y in M.MEZZANINE["S1_poly"])
    pg.note("INFO", f"Nez oblique : la mezzanine vue de l'est dépasse jusqu'à Y {bout:g} (loin du mur) ; au droit de l'escalier elle s'arrête à Y {nez:.0f} au plus.")
    for k, (y0, y1, z0, z1) in M.FENETRES.items(): pg.text(a, -(y0 + y1) / 2, z1 - 100, k, fontsize=7, ha="center", color="#1f5a70", zorder=9)
    for k in ("M8", "M5", "M2", "PT", "FRIGO", "CL2", "J7", "T1"):
        p = lib.visible("EST", k)
        if p: auto_label(pg, a, k, p, unit=70)
    return [pg]
@chap("1.6", "Vue NORD")
def c16(n):
    pg = vue_page("1.6", "NORD", "Vue NORD — depuis la cuisine, mur à droite", n); a = pg.fig.axes[0]
    for k in ("M8", "E5", "E3", "M5", "CL2", "PT"):
        p = lib.visible("NORD", k)
        if p: auto_label(pg, a, k, p, unit=70)
    return [pg]

def dessus_page(ref, titre, n, xl=(-120, 2400), yl=(-1100, 1000), keys=None, alpha_panels=False):
    pg = Page(titre, ref, n); a = pg.ax(); lib.draw_dessus(pg, a); a.set_xlim(*xl); a.set_ylim(*yl)
    ticks(a, [v for v in range(int(xl[0] // 250 * 250), int(xl[1]), 250)], [v for v in range(int(yl[0] // 250 * 250), int(yl[1]), 250)],
          "X (mm)", "Y (mm) : mezzanine en haut", yfmt=FMT_Y)
    return pg, a
@chap("1.7", "Vue de DESSUS")
def c17(n):
    pg, a = dessus_page("1.7", "Vue de DESSUS — depuis le plafond, mezzanine en haut", n, xl=(-120, 2400), yl=(-1100, 1000))
    xs = [0, 450, 650, 850, 1050, 1250]
    for x0, x1 in zip(xs, xs[1:]): dim(pg, a, (x0, -880), (x1, -880), -30, f"{x1 - x0:g}")
    dim(pg, a, (1330, -850), (1330, -300), 0, "550", horiz=False)
    pg.triad(a, (1700, -300), [(1, 0, "X"), (0, 1, "−Y")], 250)
    for k in ("M1", "M4", "M5", "M8", "PT", "FRIGO", "CL2"):
        p = lib.visible("DESSUS", k)
        if p: auto_label(pg, a, k, p, unit=90)
    pg.text(a, 0.5, 1.0, "vue de dessus (depuis le plafond) ; mezzanine hachurée en transparence : elle est au-dessus de tout", transform=a.transAxes, ha="center", fontsize=7)
    return [pg]

# ------------------------------------------------------------------ chapitre 2
def ossature_est(pg, a, with_labels=True):
    for k, (d, y0, y1, z0, z1, sec, role) in M.OSSATURE.items():
        a.add_patch(Rectangle((-y1, z0), y1 - y0, z1 - z0, fc=lib.ORANGE, ec="#a55a00", lw=0.3, alpha=0.5, zorder=1.5))
    for k, (y0, y1, z0, z1) in M.FENETRES.items():
        a.add_patch(Rectangle((-y1, z0), y1 - y0, z1 - z0, fc=lib.BLEU, ec="#3b8aa3", lw=0.6, alpha=0.6, zorder=1.6))

def nom_oss(k):
    if k in M.FENETRES: return "Fenêtre (ouverture)"
    if k in M.OSSATURE: return M.OSSATURE[k][0]
    return "Mezzanine (plancher et S1)" if k == "Mezz." else M.PIECES[k].desc

@chap("2.1", "Élévation de l'ossature", late=True)
def c21(n):
    pg = Page("Élévation de l'ossature du mur gauche (vue EST, plan Y-Z)", "2.1", n)
    a = pg.fig.add_axes((0.045, 0.13, 0.66, 0.75)); a.set_aspect("equal", adjustable="box")
    ossature_est(pg, a)
    for h0, h1, z0, z1 in lib.mezzanine_rect("EST"): a.add_patch(Rectangle((h0, z0), h1 - h0, z1 - z0, fc="#cfcfcf", ec="#555", lw=0.4, hatch="\\\\", zorder=1.7))
    a.plot([-1100, 1100], [0, 0], color="k", lw=0.8); a.plot([-1100, 1100], [M.PLAFOND_Z] * 2, color="k", lw=0.8)
    ticks(a, list(range(-1000, 1001, 250)), list(range(0, 2850, 250)), "Y (mm) : salon à gauche", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    lib.clip(a, (-1050, 970), (-100, 2850), (330, 330))
    items = []
    for k, (d, y0, y1, z0, z1, sec, role) in M.OSSATURE.items():
        h = -(y0 + y1) / 2; v = (z0 + z1) / 2
        if y1 - y0 > z1 - z0: h = -y1 + (y1 - y0) * 0.25           # traverses : point au quart, hors montants
        else: v = z0 + (z1 - z0) * 0.62
        items.append((k, (min(max(h, -1040), 960), v)))
    for k, (y0, y1, z0, z1) in M.FENETRES.items():
        items.append((k, ((max(-y1, -1050) + min(-y0, 970)) / 2, (z0 + z1) / 2)))
    items.append(("Mezz.", (600, sum(M.MEZZANINE["plancher_z"]) / 2)))
    lib.side_labels(pg, a, items, xl=-1110, xr=1030, mid=0)
    lib.legend(pg, (0.74, 0.23, 0.245, 0.65), [(k, nom_oss(k)) for k, _ in items], "2.1", n)
    pg.triad(a, None, [(-1, 0, "Y"), (0, 1, "Z")], 0) ; pg.ast("2.1")
    pg.text(a, 0.5, 1.02, "vue EST : référence = schéma d'Henri du 11/12/2026", transform=a.transAxes, ha="center", fontsize=7)
    for k, _ in items:
        if k != "Mezz.": lib.CTX["elem"][k] = n + 1
    rows = [[k, v[0], f"{v[1]} → {v[2]}", f"{v[3]} → {v[4]}", v[5], v[6]] for k, v in M.OSSATURE.items()]
    rows += [[k, "Fenêtre (ouverture)", f"{v[0]} → {v[1]}", f"{v[2]} → {v[3]}", "—", "dans le plan du mur (X < 0)"] for k, v in M.FENETRES.items()]
    out = [pg] + lib.table_pages("2.1", "Tableau de l'ossature", n + 1, ["ID", "Désignation", "Y", "Z", "Section (plan Y-Z)", "Rôle"], rows, [.07, .27, .16, .13, .13, .24], fs=6.8)
    pe = Page("Coupe horizontale E-E à Z 1500 (vue de dessus)", "2.1", n + len(out))
    b = pe.fig.add_axes((0.045, 0.13, 0.66, 0.75)); b.set_aspect("equal", adjustable="box")
    cut = lib.draw_cut(pe, b, 2, 1500, "Z"); items = []
    for k, (d, y0, y1, z0, z1, sec, role) in M.OSSATURE.items():
        if z0 < 1500 < z1:
            b.add_patch(Rectangle((-45, -y1), 45, y1 - y0, fc=lib.ORANGE, ec="#a55a00", lw=0.4, alpha=0.6, zorder=2))
            items.append((k, (-22, -(y0 + y1) / 2)))
    for k, (y0, y1, z0, z1) in M.FENETRES.items():
        b.add_patch(Rectangle((-45, -y1), 45, y1 - y0, fc=lib.BLEU, ec="#3b8aa3", lw=0.5, zorder=2.5))
        items.append((k, (-22, (max(-y1, -1000) + min(-y0, 1000)) / 2)))
    for k in M.PIECES:
        if k in cut:
            x0, x1, y0, y1, *_ = M.PIECES[k].box; items.append((k, ((x0 + x1) / 2, -(y0 + y1) / 2)))
    b.plot([0, 1300, 1300, 0, 0], [0, -M.pi(1300), 920, 920, 0], color="#555", lw=0.6, ls=":")   # mezzanine (pointillés)
    items.append(("Mezz.", (900, 600)))
    ticks(b, list(range(0, 1500, 250)), list(range(-1000, 1001, 250)), "X (mm)", "Y (mm) : mezzanine en haut", yfmt=FMT_Y)
    lib.clip(b, (-60, 1350), (-1100, 1000), (260, 0))
    lib.side_labels(pe, b, [i for i in items if i[1][0] < 0], xl=-120)
    lib.side_labels(pe, b, [i for i in items if i[1][0] >= 0], xr=1080)
    lib.legend(pe, (0.74, 0.3, 0.245, 0.58), [(k, nom_oss(k)) for k, _ in items], "2.1", n + len(out))
    pe.triad(b, None, [(1, 0, "X"), (0, 1, "−Y")], 0)
    pe.text(b, 0.5, 1.02, "coupe E-E (Z = 1500), vue de dessus ; mezzanine en pointillés ; mur à gauche", transform=b.transAxes, ha="center", fontsize=7)
    return out + [pe]

@chap("2.2", "Nez oblique")
def c22(n):
    pg = Page("Nez de mezzanine oblique (vue de dessus, mezzanine en haut)", "2.2", n)
    a = pg.fig.add_axes((0.04, 0.13, 0.55, 0.77)); a.set_aspect("equal", adjustable="box")
    lib.draw_dessus(pg, a); a.set_xlim(-60, 700); a.set_ylim(-300, 260)
    xs = [0, 700]; a.plot(xs, [-M.pi(x) for x in xs], color="#c0504d", lw=1.0, zorder=6)
    a.plot(xs, [-M.pi(x, 3) for x in xs], color="#c0504d", lw=0.5, ls="--", zorder=6)
    ticks(a, list(range(0, 701, 100)), list(range(-300, 261, 100)), "X (mm)", "Y (mm)", yfmt=FMT_Y)
    pg.triad(a, (560, -230), [(1, 0, "X"), (0, 1, "−Y")], 80)
    auto_label(pg, a, "Π : Y = 0,1348·X", (500, -M.pi(500)), unit=40); auto_label(pg, a, "Π + 3 (canal)", (150, -M.pi(150, 3)), unit=40)
    for k in ("M8", "TQ1", "PL1", "PL2"):
        b = M.PIECES[k].box; auto_label(pg, a, k, ((b[0] + b[1]) / 2, -(b[2] + b[3]) / 2), unit=35)
    t = pg.fig.add_axes((0.62, 0.13, 0.34, 0.77)); t.set_xlim(0, 1); t.set_ylim(0, 1); t.axis("off")
    pg.text(t, 0, 0.97, "920 au mur gauche, 1230 au mur droit ; angle 82,32° côté salon", fontsize=7, va="center")
    cols = ["X", "Y du nez", "Y de M8 (Π+3)", "Giron utile M8"]; xs2 = [0, .17, .40, .72]
    t.add_patch(Rectangle((0, .86), 1, .05, fc="#222", ec="none"))
    for x, c in zip(xs2, cols): pg.text(t, x + .01, .885, c, color="white", fontsize=6.8, va="center", weight="bold")
    for i, x in enumerate((0, 45, 225, 405, 450)):
        y = .86 - .05 * (i + 1)
        if i % 2 == 0: t.add_patch(Rectangle((0, y), 1, .05, fc=lib.ALT, ec="none"))
        for xx, v in zip(xs2, (f"{x}", f"{M.pi(x):.0f}", f"{M.pi(x, 3):.1f}", f"{187.5 - M.pi(x, 3):.1f}")): pg.text(t, xx + .01, y + .025, v, fontsize=6.8, va="center")
    pg.text(t, 0, 0.5, "Giron(X) = 187,5 − (0,1348·X + 3)", fontsize=7, va="center")
    pg.text(t, 0, 0.44, "Photo de relevé et tableau de lecture : à joindre (non reprise ici).", fontsize=7, va="center", color="#7e57a8")
    pg.ast("2.2"); pg.note("NE PAS OUBLIER", "Tracer le nez oblique sur le plancher de la mezzanine avant la pose : Y = 6, 30, 55, 61 aux X = 45, 225, 405, 450.")
    return [pg]

# ------------------------------------------------------------------ chapitre 3
@chap("3.1", "Fixation sur l'ossature (vue EST)")
def c31(n):
    out = []
    for z, (xl, yl, title, unit) in enumerate((((-1100, 1100), (-250, 2850), "Fixation murale : vue EST, ossature transparente", 65),
                                              ((-900, 50), (900, 1400), "Zoom : FM1, FM2, FM3 et Tm6", 14))):
        pg = Page(title, "3.1", n + z); a = pg.ax()
        a.set_xlim(*xl); a.set_ylim(*yl)
        lib.draw_vue(pg, a, "EST", pieces={"FM1", "FM2", "FM3", "Tm6"}, ossature=True)
        a.set_xlim(*xl); a.set_ylim(*yl)
        if z == 0: ticks(a, list(range(-1000, 1001, 250)), list(range(0, 2850, 250)), "Y (mm)", "Z (mm)", xfmt=lambda v: f"{-v:g}")
        else: ticks(a, list(range(-900, 1, 100)), list(range(900, 1401, 100)), "Y (mm)", "Z (mm)", xfmt=lambda v: f"{-v:g}")
        for ref, y, zz, cible, el in M.FPOINTS:
            a.plot([-y], [zz], marker="o", ms=3.2, mfc="white", mec="k", mew=0.7, zorder=8)
            auto_label(pg, a, ref, (-y, zz), unit=unit * (0.5 if z else 1))
        pg.triad(a, (xl[1] - (xl[1] - xl[0]) * .06, yl[0] + (yl[1] - yl[0]) * .75), [(-1, 0, "Y"), (0, 1, "Z")], (yl[1] - yl[0]) * .06)
        out.append(pg)
    out[0].ast("3.1"); out[1].note("CONSEIL", "Vis 5×80, tête fraisée, avant-trou Ø3,5, à travers la bande de joint (Tescon ou butyle) ; F10 à F13 à 10 du bord de V3 : repère contrôlé.")
    return out

@chap("3.2", "Fixation au sol et sous M8 (vue de dessus)")
def c32(n):
    pg, a = dessus_page("3.2", "Fixation : vue de dessus (vis de sol, vis de TQ1)", n, xl=(-120, 1500), yl=(-200, 950))
    a.set_xlim(-120, 1500); a.set_ylim(-950, 200)
    ticks(a, list(range(0, 1500, 250)), list(range(-950, 201, 250)), "X (mm)", "Y (mm)", yfmt=FMT_Y)
    for x, y in M.SOLVIS: a.add_patch(Rectangle((x - 9, -y - 9), 18, 18, fc="white", ec="k", lw=0.8, zorder=8))
    for x in M.TQ1_VIS_X:
        yy = -M.pi(x, 16.5); a.plot([x], [yy], marker="x", ms=5, color="k", mew=0.9, zorder=8)
    a.add_patch(Rectangle((-45, -950), 45, 1150, fc="#d9d9d9", ec="#777", lw=0.4, hatch="//", zorder=1))
    pg.text(a, -22, -450, "mur", fontsize=7, rotation=90, ha="center", va="center")
    pg.triad(a, (1300, 120), [(1, 0, "X"), (0, 1, "−Y")], 120)
    a.set_ylim(-950, 200)
    pg.text(a, 0.99, 0.04, "carrés blancs : vis de sol 5×70 ; croix : vis 4×60 de TQ1", transform=a.transAxes, fontsize=7, ha="right")
    pg.ast("3.2"); return [pg]
