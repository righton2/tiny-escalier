"""Chapitres : couverture, sommaire, lecture, 1 (ouvrage), 2 (support), 3 (fixation)."""
import math
import lib, iso, ens
from lib import M, Page, Rectangle, Polygon, plt, auto_label, dim, ticks, CTX
from reg import chap

KEYS_ESC = [k for k in M.PIECES if k not in M.ENVIRONNEMENT[1:]]        # FRIGO gardé, enveloppes CT retirées
FMT_Y = lambda v: f"{-v:g}"

def nom_oss(k):
    """désignation d'un repère de plan : ossature, fenêtre, mezzanine ou pièce du modèle"""
    if k in M.FENETRES: return "Fenêtre (ouverture)"
    if k in M.OSSATURE: return M.OSSATURE[k][0]
    if k in ("J7", "J8", "J9"): return "Joue J6, zone " + {"J7": "basse", "J8": "haute", "J9": "intermédiaire"}[k]
    return "Mezzanine (plancher et S1)" if k == "Mezz." else M.PIECES[k].desc

def cachee(a, k, lw=0.7):
    """contour en tirets d'une pièce cachée (vue de dessus), forme réelle pour les pièces obliques"""
    a.add_patch(Polygon([(x, -y) for x, y in iso.piece_poly(k)], fc="none", ec="#000", lw=lw, ls=(0, (3, 2)), zorder=6))

# ------------------------------------------------------------------ couverture, sommaire, lecture
class Plain(Page):
    def __init__(self):
        self.fig = plt.figure(figsize=(lib.W, lib.H)); self.texts = []; self.titre = ""

CONTENU = {"A": "vues, support, éléments, plan de travail", "B": "liste des éléments, débit, calepinage",
           "C": "fixations, ordre de pose", "D": "meuble cuisine, vigilances"}

@chap("0c", "Couverture")
def cover(n):
    """couverture « blueprint » noir et blanc (imprimante laser) : fond blanc, quadrillage de calque gris, traits noirs, cadre à repères de zones, cartouche"""
    pg = Plain(); f = pg.fig; BG, LN, AC = "#ffffff", "#000000", "#444444"; f.patch.set_facecolor(BG)
    GR = "#888888"
    Wi, Hi = lib.W, lib.H
    g = f.add_axes((0, 0, 1, 1)); g.set_xlim(0, Wi); g.set_ylim(0, Hi); g.axis("off"); g.set_zorder(0)
    for i in range(int(Wi / 0.25) + 1):                                   # quadrillage : maille 0,25in, trait fort tous les 1in
        mj = i % 4 == 0; g.plot([i * 0.25] * 2, [0, Hi], color=GR, lw=0.55 if mj else 0.25, alpha=0.35 if mj else 0.18, zorder=0)
    for i in range(int(Hi / 0.25) + 1):
        mj = i % 4 == 0; g.plot([0, Wi], [i * 0.25] * 2, color=GR, lw=0.55 if mj else 0.25, alpha=0.35 if mj else 0.18, zorder=0)
    for m, lw in ((0.25, 1.4), (0.40, 0.5)):                              # double cadre
        g.add_patch(Rectangle((m, m), Wi - 2 * m, Hi - 2 * m, fc="none", ec=LN, lw=lw, zorder=1))
    nx, ny = 8, 6                                                         # repères de zones : 1-8 en haut et en bas, A-F à gauche et à droite
    for i in range(nx + 1):
        x = 0.40 + (Wi - 0.80) * i / nx
        g.plot([x, x], [0.25, 0.40], color=LN, lw=0.5, zorder=1); g.plot([x, x], [Hi - 0.40, Hi - 0.25], color=LN, lw=0.5, zorder=1)
        if i < nx:
            xm = x + (Wi - 0.80) / nx / 2
            for y in (0.325, Hi - 0.325): g.text(xm, y, str(i + 1), color=LN, fontsize=6.5, ha="center", va="center")
    for j in range(ny + 1):
        y = 0.40 + (Hi - 0.80) * j / ny
        g.plot([0.25, 0.40], [y, y], color=LN, lw=0.5, zorder=1); g.plot([Wi - 0.40, Wi - 0.25], [y, y], color=LN, lw=0.5, zorder=1)
        if j < ny:
            ym = y + (Hi - 0.80) / ny / 2
            for x in (0.325, Wi - 0.325): g.text(x, ym, "FEDCBA"[j], color=LN, fontsize=6.5, ha="center", va="center")
    # titre
    g.text(0.75, 7.0, "E S C A L I E R", fontsize=30, weight="bold", color=LN, va="center")
    g.text(0.75, 6.35, "T I N Y", fontsize=30, weight="bold", color=LN, va="center")
    g.plot([0.75, 3.0], [5.95, 5.95], color=AC, lw=1.6)
    g.text(0.75, 5.6, f"{CTX['vol']} — {CTX['noms'][CTX['vol']]}" if CTX["vol"] else "Étude complète — plan A850", fontsize=13, color=AC, va="center")
    # cartouche (bas à droite)
    x0, x1, y0, y1, ym = 5.85, Wi - 0.40, 0.40, 1.90, 1.30
    g.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=BG, ec=LN, lw=1.2, zorder=2)); g.plot([x0, x1], [ym, ym], color=LN, lw=0.8, zorder=3)
    g.text(x0 + 0.15, (ym + y1) / 2, "ESCALIER TINY", fontsize=17, weight="bold", color=LN, va="center", zorder=3)
    g.text(x1 - 0.15, (ym + y1) / 2, f"DOCUMENT {CTX['vol']}\nPLAN A850" if CTX["vol"] else "ÉTUDE COMPLÈTE\nPLAN A850", fontsize=8.5, weight="bold", color=AC, va="center", ha="right", zorder=3, linespacing=1.4)
    cell = [("OUVRAGE", "escalier le long du mur gauche vers la mezzanine"), ("DIMENSIONS", "L 850mm × P 1250mm × H 2030mm"),
            ("CONTENU", CONTENU.get(CTX["vol"], "plans, fixation, éléments, débit, mise en œuvre")), ("ÉDITION", f"version {lib.EDITION}\ncotes en mm")]
    cw = (x1 - x0) / len(cell)
    for i, (t, v) in enumerate(cell):
        cx = x0 + i * cw
        if i: g.plot([cx, cx], [y0, ym], color=LN, lw=0.8, zorder=3)
        g.text(cx + 0.1, ym - 0.13, t, fontsize=5.8, weight="bold", color=AC, va="center", zorder=3)
        g.text(cx + 0.1, ym - 0.3, "\n".join(lib.textwrap.wrap(v, 22)) if "\n" not in v else v, fontsize=6.6, color=LN, va="top", zorder=3, linespacing=1.35)
    # perspective sud-est
    g.text(0.75, 1.30, "NOTES", fontsize=7, weight="bold", color=AC, va="center")
    g.plot([0.75, 2.0], [1.16, 1.16], color=AC, lw=0.8)
    for i, t in enumerate(("Cotes en millimètres.", "Mezzanine en transparence (hachures).", "Ossature du mur et fenêtres en gris clair.")):
        g.text(0.75, 0.98 - i * 0.2, t, fontsize=6.8, color=LN, va="center")
    a = f.add_axes((0.30, 0.245, 0.665, 0.685)); a.set_aspect("equal"); a.axis("off"); a.set_zorder(2)
    iso.draw_iso(pg, a, "SE", keys=KEYS_ESC, color_mode="blueprint", ossature=True, fenetres=True)
    def cote3(p0, p1, off, txt):                                          # cote d'architecte dans la perspective
        q0 = tuple(u + v for u, v in zip(p0, off)); q1 = tuple(u + v for u, v in zip(p1, off))
        for p, q in ((p0, q0), (p1, q1)):
            s, t = iso.proj("SE", *p), iso.proj("SE", *q); a.plot([s[0], t[0]], [s[1], t[1]], color=AC, lw=0.5, zorder=9)
        t0, t1 = iso.proj("SE", *q0), iso.proj("SE", *q1)
        a.annotate("", xy=t1, xytext=t0, arrowprops=dict(arrowstyle="<->", lw=0.8, color=AC, shrinkA=0, shrinkB=0), zorder=9)
        ang = math.degrees(math.atan2(t1[1] - t0[1], t1[0] - t0[0])); ang = ang + 180 if ang > 90 or ang < -90 else ang
        a.text((t0[0] + t1[0]) / 2, (t0[1] + t1[1]) / 2, txt, rotation=ang, color=AC, fontsize=7.5, weight="bold", ha="center", va="center", zorder=10,
               bbox=dict(fc=BG, ec="none", pad=1.5))
    cote3((0, 850, 0), (1250, 850, 0), (0, 260, 0), "1250")
    cote3((1250, 0, 0), (1250, 850, 0), (260, 0, 0), "850")
    cote3((1250, 850, 0), (1250, 850, M.MEZZANINE["plancher_z"][1]), (260, 0, 0), str(M.MEZZANINE["plancher_z"][1]))
    xl, yl = a.get_xlim(), a.get_ylim(); a.set_xlim(xl[0] - 120, xl[1] + 60); a.set_ylim(yl[0] - 60, yl[1])
    ox, oy = a.get_xlim()[0] + 330, a.get_ylim()[0] + 330                  # repère X Y Z, blanc, en bas à gauche du dessin
    for d, nom in (((1, 0, 0), "X"), ((0, 1, 0), "Y"), ((0, 0, 1), "Z")):
        dx, dy = iso.proj("SE", *d); dx0, dy0 = iso.proj("SE", 0, 0, 0); vx, vy = (dx - dx0) * 260, (dy - dy0) * 260
        a.annotate("", xy=(ox + vx, oy + vy), xytext=(ox, oy), arrowprops=dict(arrowstyle="->", lw=1.0, color=LN, shrinkA=0, shrinkB=0), zorder=9)
        a.text(ox + vx * 1.25, oy + vy * 1.25, nom, color=LN, fontsize=8, weight="bold", ha="center", va="center", zorder=9)
    g.text(Wi - 0.55, Hi - 0.62, "perspective sud-est", fontsize=7.5, color=AC, ha="right", va="center", style="italic")
    return [pg]

@chap("0s", "Sommaire", late=True)
def sommaire(n):
    from reg import CH, VOLS, LIMINAIRES
    pg = Page("Sommaire", "", n, sub="Chapitres et pages"); a = pg.ax(equal=False); a.set_xlim(0, 1); a.set_ylim(0, 1)
    refs = VOLS[CTX["vol"]][1].split(",") if CTX["vol"] else list(CH)
    items = [(r, CH[r][0]) for r in refs if CH[r][1] and r != "0c"]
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
        g = CTX["pages"].get(r); p = lib.lieu(g)[1] if g else ""; top = r.split(".")[0]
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
    pg = Page("Lecture du dossier : repères et légende", "", n, sub="Repères X, Y, Z, vues et couleurs"); a = pg.ax(equal=False); a.set_xlim(0, 1); a.set_ylim(0, 1)
    pg.sec(a, 0, 0.975, "Repères et vues")
    R = [("X", "profondeur depuis le mur gauche, vers l'est."),
         ("Y", "le long du mur, Y = 0 au nez de mezzanine AU MUR, croît vers le salon (sud) ; mezzanine et évier à Y < 0, paroi de la salle de bain à Y = −920mm."),
         ("Z", "hauteur au-dessus du plancher fini (Z = 0). Cotes en mm."),
         ("Vue SUD", "depuis le salon (horizontal X)."),
         ("Vue EST", "depuis l'entrée (horizontal −Y : salon à gauche, mezzanine à droite)."),
         ("Vue NORD", "depuis la cuisine (horizontal −X : le mur est à droite)."),
         ("Vue de DESSUS", "depuis le plafond (vertical −Y : mezzanine en haut)."),
         ("Nez oblique", "Y = 0,1348·X (7,68°)."),
         ("Vigilance", "Un repère *Vn signale un point à vérifier, détaillé au chapitre 7 (document D, Suivi).")]
    y = 0.925
    for k, t in R:
        ls = lib.textwrap.wrap(t, 125)
        pg.text(a, 0.0, y, k, fontsize=8, weight="bold", va="center")
        for j, l in enumerate(ls): pg.text(a, 0.13, y - 0.028 * j, l, fontsize=8, va="center")
        y -= 0.036 + 0.028 * (len(ls) - 1)
    y -= 0.03
    pg.sec(a, 0, y, "Légende des gris (groupes de pièces)"); y -= 0.06
    names = {"M": "Marches", "J": "Joues", "CL": "Cloisons CL", "CM": "Contremarches / cloisons", "E": "Étagères", "CI": "Cloisons de niche",
             "FN": "Fonds", "T": "Façades de tiroir", "PP": "Porte", "PS": "Planchers", "L": "Lisses de sol", "LM": "Lisse murale",
             "Tv": "Traverses", "Tm": "Tasseau mural", "Ta": "Taquets", "FM": "Tasseaux de fixation murale", "TQ": "Tasseau sous M8",
             "PL": "Platines acier", "PT": "Plan de travail", "LL": "Lisse du plan", "ENV": "Environnement (frigo)"}
    shown = [g for g in M.GROUPES if g in names]
    for i, g in enumerate(shown):
        col, ix = i % 3, i // 3; x = col * 0.33; yy = y - ix * 0.042
        fc, h = M.GROUPES[g]
        a.add_patch(Rectangle((x, yy - 0.012), 0.04, 0.026, fc=fc, ec="#222", lw=0.4, hatch=h or None))
        pg.text(a, x + 0.05, yy, f"{g} — {names[g]}", fontsize=7, va="center")
    a.add_patch(Rectangle((0.0, 0.07), 0.04, 0.026, fc="#f28c28", ec="#a55a00", alpha=0.6)); pg.text(a, 0.05, 0.083, "Ossature du mur (orange)", fontsize=7, va="center")
    a.add_patch(Rectangle((0.33, 0.07), 0.04, 0.026, fc="#9ed9ea", ec="#3b8aa3", alpha=0.7)); pg.text(a, 0.38, 0.083, "Fenêtres Fen-C et Fen-S (bleu)", fontsize=7, va="center")
    pg.note("CONSEIL", "Quatre documents : A Plans et légendes, B Débit et achats, C Fabrication et pose, D Suivi (vigilances).")
    return [pg]

# ------------------------------------------------------------------ chapitre 1
@chap("1.1", "Fiche de l'ouvrage")
def c11(n):
    pg = Page("Fiche de l'ouvrage", "1.1", n, sub="Caissons, chiffres clés, poids estimé et environnement")
    a = pg.fig.add_axes((0.04, 0.13, 0.50, 0.77)); a.set_xlim(0, 1); a.set_ylim(0, 1); a.axis("off")
    pg.sec(a, 0, 0.97, "Les 8 caissons")
    cols = ["Caisson", "h", "l", "p", "Contenu"]; xs = [0, .13, .24, .35, .46]; ph = 0.042
    a.add_patch(Rectangle((0, 0.88), 1, 0.05, fc="#222", ec="none"))
    for x, c in zip(xs, cols): pg.text(a, x + .01, 0.905, c, color="white", fontsize=7.5, va="center", weight="bold")
    for i, (c, h, l, p, t) in enumerate(M.CAISSONS):
        y = 0.88 - ph * (i + 1)
        if i % 2 == 0: a.add_patch(Rectangle((0, y), 1, ph, fc=lib.ALT, ec="none"))
        a.plot([0, 1], [y, y], color="#b9b9b4", lw=0.4, solid_capstyle="butt")                 # filet sous chaque ligne
        for x, v in zip(xs, (c, lib.mm(h), lib.mm(l), lib.mm(p), t)): pg.text(a, x + .01, y + ph / 2, v, fontsize=7, va="center")
    # poids estimé : volumes du modèle × densités supposées (lot D)
    pg.sec(a, 0, 0.495, "Poids estimé (densités supposées)"); y = 0.445
    lignes, total = ens.poids_par_ensemble()
    for nom, desc, kg in lignes:
        pg.kv(a, 0, y, f"{nom} ({desc})" + (" : indicatif" if nom == "Tiroirs" else ""), f"{kg:.0f}kg", xv=0.82, fs=7, fil=0.0185); y -= 0.039
    pg.kv(a, 0, y, "Total de l'ouvrage (frigo exclu)", f"{total:.0f}kg", xv=0.82, fs=7.5, fil=0.0185, bold=True); y -= 0.045
    for l in lib.textwrap.wrap(f"Poids = volume des pièces du modèle (fenêtre de J6, échancrures et entailles non déduites) × densité supposée : {ens.texte_densites()}. "
                               "Hypothèses à confirmer avec les fiches du fournisseur (V23).", 125):
        pg.text(a, 0, y, l, fontsize=6.2, va="center", color="#555"); y -= 0.028
    b = pg.fig.add_axes((0.58, 0.13, 0.38, 0.77)); b.set_xlim(0, 1); b.set_ylim(0, 1); b.axis("off")
    pb = lambda k: M.PIECES[k].box
    cles = [("Marches", "8 de 225mm"), ("Dernière contremarche", "230mm"), ("Largeur de l'escalier", "850mm"), ("Profondeur", "1250mm"),
            ("Hauteur de l'ouvrage", f"{lib.mm(M.MEZZANINE['plancher_z'][1])} (plancher de la mezzanine)"),
            ("Hauteur du dessus de M8", lib.mm(pb("M8")[5])),
            ("Giron des marches M1 à M4", lib.mm(pb("M1")[1] - pb("M1")[0])),
            ("Giron des marches M6 à M8", lib.mm(pb("M6")[3] - pb("M6")[2])),
            ("Plate-forme M5", f"{pb('M5')[1] - pb('M5')[0]:g} × {pb('M5')[3] - pb('M5')[2]:g}mm"),
            ("Rive au mur", f"Z {lib.mm(M.MEZZANINE['rive_z0'])}"), ("Nez oblique au mur gauche", "920mm"),
            ("Nez oblique au mur droit", "1230mm (82,32°)"), ("Plafond au mur gauche", f"Z {lib.mm(M.PLAFOND_Z)}")]
    env = [("Frigo", "595 × 545 × 818mm"), ("Jeu latéral du frigo", f"{lib.mm(350 + M.PIECES['FRIGO'].box[2])} côté AP1, 0 côté CL2"), ("Plan de travail", "CP Twin Okoumé 18mm"),
           ("Dessus du plan de travail", "Z 900mm"), ("Nez de la mezzanine", "S1"), ("Porte la mezzanine", "R1"),
           ("Modèle", f"{len(M.PIECES)} boîtes (83 sans PL1 et PL2)")]
    pg.sec(b, 0, 0.97, "Chiffres clés"); y = 0.915
    for k, v in cles: pg.kv(b, 0, y, k, v, xv=0.5, fs=7.2, fil=0.02); y -= 0.04
    y -= 0.04; pg.sec(b, 0, y, "Environnement"); y -= 0.055
    for k, v in env: pg.kv(b, 0, y, k, v, xv=0.5, fs=7.2, fil=0.02); y -= 0.04
    pg.ast("1.1"); pg.note("ATTENTION", "Cotes de la mezzanine lues sur photo (V8) ; platines saillantes (V5) ; plan de travail porteur (V14).")
    return [pg]

def persp(ref, cam, titre, n, sub):
    pg = Page(titre, ref, n, sub=sub); a = pg.ax(lib.PLAN)
    iso.draw_iso(pg, a, cam, keys=KEYS_ESC, ossature=True, fenetres=True)
    iso.triad_iso(pg, a, cam)
    pg.text(a, 0.5, 0.995, f"perspective {cam} (observateur au {'sud-est' if cam == 'SE' else 'nord-est'}) ; mur gauche et mezzanine en transparence", transform=a.transAxes, ha="center", fontsize=7)
    ids = iso.label_ids(pg, a, cam, ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "PT", "FRIGO", "CL2", "T1", "L7", "PL1", "J6"])
    fen = [k for k, (y0, y1, z0, z1) in M.FENETRES.items() if auto_label(pg, a, k, iso.proj(cam, -1, (y0 + y1) / 2, z1 - 60), fs=6.5)]
    lib.legend(pg, lib.LEG, [(k, nom_oss(k)) for k in ids + fen], ref, n, note="orange : ossature du mur ; bleu : fenêtres")
    return [pg]
@chap("1.2", "Perspective depuis le sud-est", late=True)
def c12(n): return persp("1.2", "SE", "Perspective depuis le sud-est", n, "Vue d'ensemble, côté salon")
@chap("1.3", "Perspective depuis le nord-est", late=True)
def c13(n): return persp("1.3", "NE", "Perspective depuis le nord-est", n, "Vue d'ensemble, côté cuisine")

def cotes_vue(pg, a, vue):
    """lot C : taille de chaque élément (flèches) et report des positions sur les axes, vues SUD / EST / NORD"""
    mar = [f"M{i}" for i in range(1, 9)]; R = lib.rects(vue, mar + ["PP", "T1", "PL1"])
    zs = [0] + [M.PIECES[m].box[5] for m in mar]; z_pl = M.MEZZANINE["plancher_z"][1]
    rises = lambda bord: [(zs[i], zs[i + 1], bord) for i in range(8)]
    hs = sorted({v for k in mar for v in R[k][:2]})
    if vue == "SUD":
        lib.cotes(pg, a, [(R[k][0], R[k][1], 0) for k in ("PP", "T1")], -190, -60)
        lib.cotes(pg, a, rises(1250), 1520, 80, horiz=False)
        lib.cotes(pg, a, [(R[k][2], R[k][3], R[k][0]) for k in ("PP", "PL1")], -95, -60, horiz=False)
    elif vue == "NORD":
        lib.cotes(pg, a, [(R[k][0], R[k][1], 0) for k in mar], -190, -60)
        lib.cotes(pg, a, rises(-1250), -1480, -80, horiz=False)
    else:
        lib.cotes(pg, a, [(R["M1"][0], R["M1"][1], 0)], -190, -60)
        lib.cotes(pg, a, rises(0), 70, 80, horiz=False)
        for k, (y0, y1, z0, z1) in M.FENETRES.items():
            zm = (z0 + z1) / 2; h0, h1 = -y1, -y0
            lib.cotes(pg, a, [(h0, h1, z0 + (z1 - z0) * 0.2)], z0 + (z1 - z0) * 0.2, 1, fs=5.5)
            lib.cotes(pg, a, [(z0, z1, h0)], (h0 + h1) / 2 + (h1 - h0) * 0.28, 1, horiz=False, fs=5.5)
        hs = sorted({v for k in mar for v in R[k][:2]} | {v for k, (y0, y1, z0, z1) in M.FENETRES.items() for v in (-y1, -y0)} - {-M.FENETRES["Fen-S"][0]})
    zt = zs + [z_pl] + ([v for _, (y0, y1, z0, z1) in M.FENETRES.items() for v in (z0, z1)] if vue == "EST" else [])
    lib.positions(a, hs, zt, fx=(lambda v: f"{-v:g}") if vue != "SUD" else (lambda v: f"{v:g}"), tol=18, rot=0)

def vue_page(ref, vue, titre, n, sub, ossature=False):
    """vue SUD / EST / NORD : schéma à gauche (fenêtre de tracé réservée aux étiquettes en marge), légende à droite.
    Retourne (page, axes, fenêtre x, fenêtre y) ; l'appelant pose les étiquettes puis la légende."""
    pg = Page(titre, ref, n, sub=sub); a = pg.ax(lib.PLAN)
    lib.draw_vue(pg, a, vue, ossature=ossature)
    if vue == "SUD":
        xw, yw = (-150, 2400), (-250, 2200); mg = lib.marge(lib.PLAN, (2550, 2450), cols=1); marges = (mg, 0)
        ticks(a, list(range(0, 2400, 250)), list(range(0, 2001, 250)), "X (mm)", "Z (mm)")
        xs = [0, 450, 650, 850, 1050, 1250]
        for x0, x1 in zip(xs, xs[1:]): dim(pg, a, (x0, 0), (x1, 0), -110, f"{x1 - x0:g}")
        pg.triad(a, (1500, 300), [(1, 0, "X"), (0, 1, "Z")], 250)
    elif vue == "NORD":
        xw, yw = (-2400, 150), (-250, 2200); mg = lib.marge(lib.PLAN, (2550, 2450), cols=1); marges = (0, mg)
        ticks(a, list(range(-2250, 1, 250)), list(range(0, 2001, 250)), "−X (mm) : mur à droite", "Z (mm)", xfmt=lambda v: f"{-v:g}")
        dim(pg, a, (-1250, 0), (0, 0), -110, "1250")
        pg.triad(a, (-1900, 300), [(-1, 0, "X"), (0, 1, "Z")], 250)
    else:
        xw, yw = (-1100, 1100), (-250, 2200); mg = lib.marge(lib.PLAN, (2200, 2450), cols=2); marges = (mg, mg)
        ticks(a, list(range(-1000, 1001, 250)), list(range(0, 2001, 250)), "Y (mm) : salon à gauche, mezzanine à droite", "Z (mm)", xfmt=lambda v: f"{-v:g}")
        ys = [850, 562.5, 375, 187.5, 0]
        for y0, y1 in zip(ys, ys[1:]): dim(pg, a, (-y0, 0), (-y1, 0), -110, f"{y0 - y1:g}")
        pg.triad(a, (700, 300), [(-1, 0, "Y"), (0, 1, "Z")], 250)
    if vue in ("SUD", "NORD"):
        dim(pg, a, (1330 if vue == "SUD" else -1330, 0), (1330 if vue == "SUD" else -1330, 1800), 60, "1800", horiz=False)
        dim(pg, a, (1330 if vue == "SUD" else -1330, 1800), (1330 if vue == "SUD" else -1330, 2030), 60, "230", horiz=False)
    cotes_vue(pg, a, vue)
    pg.text(a, 0.5, 1.012, lib.VUES[vue]["title"], transform=a.transAxes, ha="center", fontsize=8)
    lib.clip(a, xw, yw, marges)
    return pg, a, xw, yw

def etiquetes(pg, a, items, xw, ref, n, xl=True, xr=False, mid=None, note=""):
    """étiquettes en marge (colonne gauche et/ou droite de la fenêtre xw) + légende encadrée à droite"""
    lib.side_labels(pg, a, items, xl=xw[0] - 45 if xl else None, xr=xw[1] + 45 if xr else None, mid=mid)
    lib.legend(pg, lib.LEG, [(k, nom_oss(k)) for k, _ in items], ref, n, note=note)

@chap("1.4", "Vue SUD", late=True)
def c14(n):
    pg, a, xw, yw = vue_page("1.4", "SUD", "Vue SUD — depuis le salon", n, "Façade des marches et des caissons")
    items = []
    for k in ("M1", "M4", "M5", "M8", "PP", "T1", "PL1"):
        b = M.PIECES[k].box; items.append((k, ((b[0] + b[1]) / 2, (b[4] + b[5]) / 2)))
    etiquetes(pg, a, items, xw, "1.4", n)
    pg.note("INFO", "Le mur gauche est vu par la tranche : les fenêtres n'apparaissent pas sur cette vue (voir vue EST, coupes D et E).")
    return [pg]
@chap("1.5", "Vue EST", late=True)
def c15(n):
    pg, a, xw, yw = vue_page("1.5", "EST", "Vue EST — depuis l'entrée", n, "Profil de la volée, de la mezzanine et du mur", ossature=True)
    nez = M.pi(450, 0); bout = max(y for _, y in M.MEZZANINE["S1_poly"])
    pg.note("INFO", f"Nez oblique : la mezzanine vue de l'est dépasse jusqu'à Y {lib.mm(bout)} (loin du mur) ; au droit de l'escalier elle s'arrête à Y {lib.mm(round(nez))} au plus.")
    items = [(k, (-(y0 + y1) / 2, (z0 + z1) / 2)) for k, (y0, y1, z0, z1) in M.FENETRES.items()]
    for k in ("M8", "M5", "M2", "PT", "FRIGO", "CL2", "J6", "T1"):
        p = lib.visible("EST", k)
        if p: items.append((k, p))
    etiquetes(pg, a, items, xw, "1.5", n, xl=True, xr=True, mid=0, note="orange : ossature du mur ; bleu : fenêtres")
    return [pg]
@chap("1.6", "Vue NORD", late=True)
def c16(n):
    pg, a, xw, yw = vue_page("1.6", "NORD", "Vue NORD — depuis la cuisine, mur à droite", n, "Vue depuis la cuisine, mur à droite")
    items = []
    for k in ("M8", "E5", "E3", "M5", "CL2", "PT"):
        p = lib.visible("NORD", k)
        if p: items.append((k, p))
    etiquetes(pg, a, items, xw, "1.6", n, xl=False, xr=True)
    return [pg]

def dessus_page(ref, titre, n, sub="", xl=(-120, 2400), yl=(-1100, 1000), keys=None, alpha_panels=False):
    pg = Page(titre, ref, n, sub=sub); a = pg.ax(lib.PLAN); lib.draw_dessus(pg, a); a.set_xlim(*xl); a.set_ylim(*yl)
    ticks(a, [v for v in range(int(xl[0] // 250 * 250), int(xl[1]), 250)], [v for v in range(int(yl[0] // 250 * 250), int(yl[1]), 250)],
          "X (mm)", "Y (mm) : mezzanine en haut", yfmt=FMT_Y)
    return pg, a
@chap("1.7", "Vue de DESSUS", late=True)
def c17(n):
    xw, yw = (-330, 1500), (-1120, 1110)
    pg, a = dessus_page("1.7", "Vue de DESSUS — depuis le plafond, mezzanine en haut", n, "Emprise au sol (cotes X, Y), niveau Z de chaque marche", xl=xw, yl=yw)
    B = {k: M.PIECES[k].box for k in M.PIECES}; nord = M.pi(0, 3)       # M8 : bord nord oblique, cote au mur
    mar = [f"M{i}" for i in range(1, 9)]
    lib.cotes(pg, a, [(B[k][0], B[k][1], -B[k][3]) for k in mar], -910, -75)
    lib.cotes(pg, a, [(0, B["M1"][1], -B["M1"][3])], -1060, -75)
    lib.cotes(pg, a, [(B[k][0], B[k][1], -B[k][2]) for k in ("PTa", "PT")], -B["PT"][2] + 50, 70)
    lib.cotes(pg, a, [(-B[k][3], -(nord if k == "M8" else B[k][2]), 0) for k in ("M5", "M6", "M7", "M8", "PT")], -80, -95, horiz=False)
    lib.cotes(pg, a, [(-B[k][3], -B[k][2], B[k][1]) for k in ("M1", "PTa")], 1330, 95, horiz=False)
    lib.positions(a, [0, 450, 600, 650, 850, 1050, 1250], [-v for v in (-920, 0, round(M.pi(450, 3), 1), 187.5, 250, 300, 375, 562.5, 850)], fy=FMT_Y)
    for k in mar:
        x0, x1, y0, y1, z0, z1 = B[k]
        pg.text(a, (x0 + x1) / 2, -(y0 + y1) / 2 + (0 if k != "M8" else -20), f"{k}\nZ {lib.mm(z1)}", fontsize=6, ha="center", va="center", zorder=9, bbox=dict(fc=lib.PALE, ec="none", pad=0.6))
    pg.triad(a, None, [(1, 0, "X"), (0, 1, "−Y")], 0)
    pg.text(a, 0.5, 1.0, "mezzanine hachurée en transparence ; Z = dessus de la marche ; M8 : bord nord oblique, cote au mur (123.8mm à X 450mm)", transform=a.transAxes, ha="center", fontsize=6.5)
    mg = lib.marge(lib.PLAN, (1830, 2230), cols=1); lib.clip(a, xw, yw, (0, mg))
    items = []
    for k in ("M1", "M4", "M5", "M8", "PT", "FRIGO", "CL2"):
        p = lib.visible("DESSUS", k)
        if p: items.append((k, p))
    etiquetes(pg, a, items, xw, "1.7", n, xl=False, xr=True)
    return [pg]

# ------------------------------------------------------------------ chapitre 2
def ossature_est(pg, a, with_labels=True):
    for k, (d, y0, y1, z0, z1, sec, role) in M.OSSATURE.items():
        a.add_patch(Rectangle((-y1, z0), y1 - y0, z1 - z0, fc=lib.ORANGE, ec="#a55a00", lw=0.3, alpha=0.5, zorder=1.5))
    for k, (y0, y1, z0, z1) in M.FENETRES.items():
        a.add_patch(Rectangle((-y1, z0), y1 - y0, z1 - z0, fc=lib.BLEU, ec="#3b8aa3", lw=0.6, alpha=0.6, zorder=1.6))

@chap("2.1", "Élévation de l'ossature", late=True)
def c21(n):
    pg = Page("Élévation de l'ossature du mur gauche (vue EST, plan Y-Z)", "2.1", n, sub="Montants, traverses et fenêtres du mur")
    a = pg.fig.add_axes((0.045, 0.13, 0.66, 0.75)); a.set_aspect("equal", adjustable="box")
    ossature_est(pg, a)
    for h0, h1, z0, z1 in lib.mezzanine_rect("EST"): a.add_patch(Rectangle((h0, z0), h1 - h0, z1 - z0, fc="#cfcfcf", ec="#555", lw=0.4, hatch="\\\\", zorder=1.7))
    a.plot([-1500, 1100], [0, 0], color="k", lw=0.8); a.plot([-1500, 1100], [M.PLAFOND_Z] * 2, color="k", lw=0.8)
    ticks(a, list(range(-1000, 1001, 250)), list(range(0, 2850, 250)), "Y (mm) : salon à gauche", "Z (mm)", xfmt=lambda v: f"{-v:g}")
    for k, (y0, y1, z0, z1) in M.FENETRES.items():
        lib.cotes(pg, a, [(-y1, -y0, z0 + (z1 - z0) * 0.2)], z0 + (z1 - z0) * 0.2, 1, fs=5.5)
        lib.cotes(pg, a, [(z0, z1, -y1)], -y1 + (y1 - y0) * 0.28, 1, horiz=False, fs=5.5)
    lib.positions(a, [-v for m in M.OSSATURE.values() for v in m[1:3]] + [-v for f in M.FENETRES.values() for v in f[:2]],
                  [v for m in M.OSSATURE.values() for v in m[3:5]] + [M.PLAFOND_Z], fx=lambda v: f"{-v:g}", tol=34, rot=90)
    lib.clip(a, (-1480, 970), (-100, 2850), (330, 330))
    items = []
    for k, (d, y0, y1, z0, z1, sec, role) in M.OSSATURE.items():
        h = -(y0 + y1) / 2; v = (z0 + z1) / 2
        if y1 - y0 > z1 - z0: h = -y1 + (y1 - y0) * 0.25           # traverses : point au quart, hors montants
        else: v = z0 + (z1 - z0) * 0.62
        items.append((k, (min(max(h, -1470), 960), v)))
    for k, (y0, y1, z0, z1) in M.FENETRES.items():
        items.append((k, ((max(-y1, -1480) + min(-y0, 970)) / 2, (z0 + z1) / 2)))
    items.append(("Mezz.", (600, sum(M.MEZZANINE["plancher_z"]) / 2)))
    lib.side_labels(pg, a, items, xl=-1540, xr=1030, mid=0)
    lib.legend(pg, (0.74, 0.23, 0.245, 0.65), [(k, nom_oss(k)) for k, _ in items], "2.1", n)
    pg.triad(a, None, [(-1, 0, "Y"), (0, 1, "Z")], 0) ; pg.ast("2.1")
    pg.text(a, 0.5, 1.02, "vue EST : salon à gauche, mezzanine à droite ; ossature : schéma du 11/12 recalé au relevé du 17/12/2026, corrigé les 19 et 20/12", transform=a.transAxes, ha="center", fontsize=7)
    for k, _ in items:
        if k != "Mezz.": lib.CTX["elem"][k] = n + 1
    rows = [[k, v[0], f"{v[1]} → {v[2]}mm", f"{v[3]} → {v[4]}mm", v[5], v[6]] for k, v in M.OSSATURE.items()]
    rows += [[k, "Fenêtre (ouverture)", f"{v[0]} → {v[1]}mm", f"{v[2]} → {v[3]}mm", "—", "dans le plan du mur (X < 0)"] for k, v in M.FENETRES.items()]
    out = [pg] + lib.table_pages("2.1", "Tableau de l'ossature", n + 1, ["ID", "Désignation", "Y", "Z", "Section (plan Y-Z)", "Rôle"], rows, [.07, .27, .16, .13, .13, .24], fs=6.8, sub="Position, section et rôle de chaque pièce d'ossature")
    pe = Page("Coupe E : coupe horizontale à Z 1500mm (vue de dessus)", "2.1", n + len(out), sub="Montants et fenêtres du mur, vus en plan")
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
    ck = [k for k in M.PIECES if k in cut]; Rz = lib.rects("DESSUS", ck)
    lib.cotes(pe, b, [(r[0], r[1], r[2]) for r in Rz.values()], -930, -60, minlen=130)
    lib.cotes(pe, b, [(r[2], r[3], r[1]) for r in Rz.values()], 520, 70, horiz=False, minlen=130)
    lib.positions(b, [v for r in Rz.values() for v in r[:2]] + [-45], [v for r in Rz.values() for v in r[2:]] + [-920, 0], fy=FMT_Y, tol=25)
    lib.clip(b, (-60, 1350), (-1100, 1000), (260, 0))
    lib.side_labels(pe, b, [i for i in items if i[1][0] < 0], xl=-120)
    lib.side_labels(pe, b, [i for i in items if i[1][0] >= 0], xr=1080)
    lib.legend(pe, (0.74, 0.3, 0.245, 0.58), [(k, nom_oss(k)) for k, _ in items], "2.1", n + len(out))
    pe.triad(b, None, [(1, 0, "X"), (0, 1, "−Y")], 0)
    pe.text(b, 0.5, 1.02, "coupe E (Z = 1500mm), vue de dessus ; mezzanine en pointillés ; mur à gauche", transform=b.transAxes, ha="center", fontsize=7)
    return out + [pe]

@chap("2.2", "Nez oblique", late=True)
def c22(n):
    pg = Page("Nez de mezzanine oblique (vue de dessus, mezzanine en haut)", "2.2", n, sub="Tracé du nez et giron utile de M8")
    rect = (0.04, 0.13, 0.55, 0.77)
    a = pg.fig.add_axes(rect); a.set_aspect("equal", adjustable="box")
    lib.draw_dessus(pg, a)
    xs = [0, 700]; a.plot(xs, [-M.pi(x) for x in xs], color="#c0504d", lw=1.0, zorder=6)
    a.plot(xs, [-M.pi(x, 3) for x in xs], color="#c0504d", lw=0.5, ls="--", zorder=6)
    ticks(a, list(range(0, 701, 100)), list(range(-300, 261, 100)), "X (mm)", "Y (mm)", yfmt=FMT_Y)
    pg.triad(a, (560, -230), [(1, 0, "X"), (0, 1, "−Y")], 80)
    lib.cotes(pg, a, [(0, 450, -187.5)], -235, -45)
    lib.cotes(pg, a, [(-187.5, -M.pi(0, 3), 0)], -35, 1, horiz=False)
    lib.cotes(pg, a, [(-187.5, -M.pi(450, 3), 450)], 490, 1, horiz=False)
    lib.positions(a, [0, 45, 225, 405, 450], [-187.5, -round(M.pi(450, 3), 1), -3, 0], fy=FMT_Y, tol=8)
    items = [("nez oblique", (500, -M.pi(500))), ("nez oblique + 3mm", (150, -M.pi(150, 3)))]
    for k in ("M8", "TQ1", "PL1", "PL2"):
        b = M.PIECES[k].box; items.append((k, ((b[0] + b[1]) / 2, -(b[2] + b[3]) / 2)))
    xw, yw = (-60, 700), (-300, 260); mg = lib.marge(rect, (760, 560)); lib.clip(a, xw, yw, (mg, mg))
    lib.side_labels(pg, a, items, xr=xw[1] + 45)                  # toutes les étiquettes à droite : « nez oblique + 3mm » est long
    t = pg.fig.add_axes((0.62, 0.13, 0.34, 0.77)); t.set_xlim(0, 1); t.set_ylim(0, 1); t.axis("off")
    pg.text(t, 0, 0.97, "920mm au mur gauche, 1230mm au mur droit ; angle 82,32° côté salon", fontsize=7, va="center")
    cols = ["X", "Y du nez oblique", "Y de M8", "Giron utile M8"]; xs2 = [0, .13, .42, .66]
    t.add_patch(Rectangle((0, .86), 1, .05, fc="#222", ec="none"))
    for x, c in zip(xs2, cols): pg.text(t, x + .01, .885, c, color="white", fontsize=6.8, va="center", weight="bold")
    for i, x in enumerate((0, 45, 225, 405, 450)):
        y = .86 - .05 * (i + 1)
        if i % 2 == 0: t.add_patch(Rectangle((0, y), 1, .05, fc=lib.ALT, ec="none"))
        t.plot([0, 1], [y, y], color="#b9b9b4", lw=0.4, solid_capstyle="butt")                 # filet sous chaque ligne
        for xx, v in zip(xs2, (f"{x}mm", f"{M.pi(x):.0f}mm", f"{M.pi(x, 3):.1f}mm", f"{187.5 - M.pi(x, 3):.1f}mm")): pg.text(t, xx + .01, y + .025, v, fontsize=6.8, va="center")
    pg.text(t, 0, 0.5, "Y de M8 = nez oblique + 3mm", fontsize=7, va="center")
    pg.text(t, 0, 0.45, "Giron(X) = 187,5mm − (0,1348·X + 3mm)", fontsize=7, va="center")
    ent = [("nez oblique", "Y = 0,1348·X"), ("nez oblique + 3mm", "canal des platines")] + [(k, nom_oss(k)) for k, _ in items[2:]]
    lib.legend(pg, (0.62, 0.13, 0.34, 0.27), ent, "2.2", n, xn=0.40)
    pg.ast("2.2"); pg.note("NE PAS OUBLIER", "Tracer le nez oblique sur le plancher de la mezzanine avant la pose : Y = 6mm, 30mm, 55mm, 61mm aux X = 45mm, 225mm, 405mm, 450mm.")
    return [pg]

# ------------------------------------------------------------------ chapitre 3
@chap("3.1", "Fixation sur l'ossature (vue EST)", late=True)
def c31(n):
    out = []; P_ = {k: M.PIECES[k].box for k in ("FM1", "FM2", "FM3", "Tm6")}
    cfg = (((-1100, 1100), (-250, 2850), "Fixation murale : vue EST, ossature transparente", "Position des vis F1 à F15 sur l'ossature"),
           ((-920, 170), (900, 1400), "Zoom sur les tasseaux de fixation murale FM1, FM2 et Tm6", "Cotes des tasseaux et positions des vis"),
           ((-960, -690), (-80, 1140), "Zoom sur le tasseau de fixation murale FM3", "Cotes de FM3 et positions de F10 à F13"))
    for z, (xl, yl, title, sub) in enumerate(cfg):
        pg = Page(title, "3.1", n + z, sub=sub); a = pg.ax(lib.PLAN)
        lib.draw_vue(pg, a, "EST", pieces={"FM1", "FM2", "FM3", "Tm6"}, ossature=True)
        if z == 0: ticks(a, list(range(-1000, 1001, 250)), list(range(0, 2850, 250)), "Y (mm)", "Z (mm)", xfmt=lambda v: f"{-v:g}")
        else: ticks(a, list(range(-900, 1, 100)), list(range(0, 1401, 100)), "Y (mm)", "Z (mm)", xfmt=lambda v: f"{-v:g}")
        items, ent = [], []
        for ref, y, zz, cible, el in M.FPOINTS:
            lib.vis(a, -y, zz, "5×80", ms=4.2 if z == 0 else 6.4)
            if xl[0] < -y < xl[1] and yl[0] < zz < yl[1]: items.append((ref, (-y, zz))); ent.append((ref, f"Vis 5×80 dans {cible} ({el})"))
        for k in P_:
            h0, h1, z0, z1 = lib.box_rect("EST", M.PIECES[k].box); h0, h1, z0, z1 = max(h0, xl[0]), min(h1, xl[1]), max(z0, yl[0]), min(z1, yl[1])
            if h0 < h1 and z0 < z1: items.append((k, ((h0 + h1) / 2, (z0 + z1) / 2))); ent.append((k, M.PIECES[k].desc))
        if z == 0:
            lib.cotes(pg, a, [(-P_[k][3], -P_[k][2], P_[k][5]) for k in ("FM1", "FM2")], 750, -110)
            lib.cotes(pg, a, [(0, P_["FM3"][5], -P_["FM3"][3])], -960, -90, horiz=False)
            lib.positions(a, [-850, -805, -400, 0], [0, 1059, 1329], fx=lambda v: f"{-v:g}")
        elif z == 1:
            f_ = [p for p in M.FPOINTS if p[4] != "FM3"]
            lib.cotes(pg, a, [(-P_[k][3], -P_[k][2], P_[k][5]) for k in ("FM1", "FM2")], 1200, 70)
            lib.cotes(pg, a, [(-P_["Tm6"][3], -P_["Tm6"][2], P_["Tm6"][5])], 1365, 50)
            lib.cotes(pg, a, [(P_["FM2"][4], P_["FM2"][5], 0)], 30, 40, horiz=False)
            lib.cotes(pg, a, [(P_["FM1"][4], P_["FM1"][5], -P_["FM1"][3])], -905, -40, horiz=False)
            lib.cotes(pg, a, [(P_["Tm6"][4], P_["Tm6"][5], -P_["Tm6"][3])], -590, -40, horiz=False)
            lib.chaine(pg, a, [(-y, zz) for _, y, zz, _, el in f_ if el != "Tm6"], 945, cote=-1)
            lib.chaine(pg, a, [(zz, -y) for _, y, zz, _, el in f_ if el == "Tm6" or y in (60, 500)], 80, horiz=False)
            lib.positions(a, [-800, -550.5, -400, -375, 0], [P_[k][i] for k in ("FM1", "FM2", "Tm6") for i in (4, 5)], fx=lambda v: f"{-v:g}")
        else:
            f3 = [p for p in M.FPOINTS if p[4] == "FM3"]
            lib.cotes(pg, a, [(0, P_["FM3"][5], -P_["FM3"][3])], -925, -35, horiz=False)
            lib.cotes(pg, a, [(-P_["FM3"][3], -P_["FM3"][2], 0)], -40, -40)
            lib.chaine(pg, a, [(zz, -y) for _, y, zz, *_ in f3], -740, horiz=False)
            lib.positions(a, [-850, -805], [0] + [p[2] for p in f3] + [P_["FM3"][5]], fx=lambda v: f"{-v:g}")
        mg = lib.marge(lib.PLAN, (xl[1] - xl[0], yl[1] - yl[0])); lib.clip(a, xl, yl, (mg, mg))
        lib.side_labels(pg, a, items, xl=xl[0] - 45, xr=xl[1] + 45, mid=(xl[0] + xl[1]) / 2)
        lib.legend(pg, lib.LEG, ent, "3.1", n + z, note="orange : ossature du mur ; bleu : fenêtres")
        lib.legende_vis(pg, (0.725, 0.13, 0.265, 0.045), [("5×80", "F1 à F15 ; L7 : 4 vis à placer (V21)")])
        pg.triad(a, (xl[1] - (xl[1] - xl[0]) * .06, yl[0] + (yl[1] - yl[0]) * .75), [(-1, 0, "Y"), (0, 1, "Z")], (yl[1] - yl[0]) * .06)
        out.append(pg)
    out[0].ast("3.1"); out[2].note("CONSEIL", "Vis 5×80, tête fraisée, avant-trou Ø3,5mm, à travers la bande de joint (Tescon ou butyle) ; F10 à F13 à Y 844, au milieu du recouvrement FM3/V3 (838-850, 12 de large, 6 de chaque bord) : repère à contrôler.")
    return out

@chap("3.2", "Fixation au sol et sous M8 (vue de dessus)", late=True)
def c32(n):
    xw, yw = (-330, 1500), (-1000, 210)
    pg, a = dessus_page("3.2", "Fixation au sol et sous M8 : vue de dessus (positions des vis)", n, "Vis de sol, de TQ1, de M5 et de PTa ; cotes cumulées depuis X = 0 et Y = 0", xl=xw, yl=yw)
    ticks(a, list(range(0, 1500, 250)), list(range(-1000, 211, 250)), "X (mm)", "Y (mm)", yfmt=FMT_Y)
    a.add_patch(Rectangle((-45, -950), 45, 1150, fc="#d9d9d9", ec="#777", lw=0.4, hatch="//", zorder=1))
    pg.text(a, -22, -450, "mur", fontsize=7, rotation=90, ha="center", va="center")
    tq = [(x, -M.pi(x, 16.5)) for x in M.TQ1_VIS_X]
    for t, pts in (("5×70", [(x, -y) for x, y in M.SOLVIS]), ("4×60", tq), ("4×40", [(x, -y) for x, y in M.M5_VIS]), ("4×50", [(x, -y) for x, y in M.W_VIS])):
        for x, y in pts: lib.vis(a, x, y, t, ms=5.6)
    B = {k: M.PIECES[k].box for k in ("L1", "L2", "L3", "L4", "L5", "LM", "FM1", "TQ1")}
    lib.chaine(pg, a, [(x, -y) for x, y in M.SOLVIS if y == 827.5], -880, cote=-1)
    lib.chaine(pg, a, [(x, -y) for x, y in M.SOLVIS if y in (272.5, 322.5)], -235, cote=1)
    lib.chaine(pg, a, tq, 20, cote=1)
    lib.chaine(pg, a, [(x, -y) for x, y in M.W_VIS], -105, cote=1)
    lib.chaine(pg, a, [(-y, x) for x, y in M.SOLVIS if x == 49.5], -110, horiz=False, cote=-1)
    lib.chaine(pg, a, [(-y, x) for x, y in M.M5_VIS], -250, horiz=False, cote=-1)
    lib.chaine(pg, a, [(-y, x) for x, y in M.SOLVIS if x == 427.5], 1320, horiz=False, cote=1)
    lib.cotes(pg, a, [(B[k][0], B[k][1], -B[k][3]) for k in ("L3", "L2")], -760, 60)
    lib.cotes(pg, a, [(B[k][0], B[k][1], -B[k][3]) for k in ("L4", "L1")], -390, -60)
    lib.cotes(pg, a, [(B["TQ1"][0], B["TQ1"][1], -60)], -115, 40)
    lib.cotes(pg, a, [(-B["LM"][3], -B["LM"][2], B["LM"][1])], 130, 80, horiz=False)
    lib.cotes(pg, a, [(-B["FM1"][3], -B["FM1"][2], B["FM1"][1])], 210, 80, horiz=False)
    lib.cotes(pg, a, [(-B["L5"][3], -B["L5"][2], B["L5"][0])], 340, -80, horiz=False)
    lib.cotes(pg, a, [(-B[k][3], -B[k][2], B[k][1]) for k in ("L1", "L2")], 1270, 45, horiz=False)
    lib.positions(a, [0, 27, 72, 405, 450, 600, 1238], [-v for v in (250, 295, 345, 400, 800, 850)], fy=FMT_Y)
    pg.triad(a, (1300, 120), [(1, 0, "X"), (0, 1, "−Y")], 120)
    items, ent = [], []
    for k in [k for k, p in M.PIECES.items() if p.grp in ("L", "LM", "TQ", "PL")] + ["PTa"]:
        x0, x1, y0, y1, *_ = M.PIECES[k].box; p = lib.visible("DESSUS", k)
        if p is None: cachee(a, k); p = ((x0 + x1) / 2, -(y0 + y1) / 2)
        items.append((k, p)); ent.append((k, M.PIECES[k].desc))
    mg = lib.marge(lib.PLAN, (1830, 1210)); lib.clip(a, xw, yw, (0, mg))
    lib.side_labels(pg, a, items, xr=xw[1] + 45)
    lib.legend(pg, lib.LEG, ent, "3.2", n, note="contour en tirets : pièce cachée")
    nb = len(M.SOLVIS)
    lib.legende_vis(pg, (0.725, 0.13, 0.265, 0.115), [("5×70", f"{nb} : LM, L1 à L5 → plancher"), ("4×60", f"{len(tq)} : TQ1 → M8, par dessous"),
                                                      ("4×40", f"{len(M.M5_VIS)} : M5 → FM1"), ("4×50", f"{len(M.W_VIS)} : PTa → M4, en biais")])
    pg.ast("3.2"); return [pg]
