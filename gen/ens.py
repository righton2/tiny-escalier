"""Ensembles du tableau des éléments (4.5), poids estimé (1.1) et dimensions réelles des pièces (lot D).
Aucune cote ici : tout vient de model/model.py. Seules les densités sont des hypothèses (DENSITES)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "model"))
import model as M

# ---- pièces particulières ------------------------------------------------------------------------------
ZONES = ("J7", "J8", "J9")                    # boîtes de contrôle : zones basse, haute et intermédiaire de J6
JOUE = ("J6",) + ZONES                        # une seule pièce, J6 (20/12) : J7/J8/J9 ne sont que ses zones
REELLES = {"TQ1": (393, 45, 27), "PL1": (250, 40, 3), "PL2": (250, 40, 3)}      # dimensions réelles des pièces obliques étroites

def joue_emprise():
    bx = [M.PIECES[k].box for k in JOUE]
    return (max(b[5] for b in bx) - min(b[4] for b in bx), max(b[3] for b in bx) - min(b[2] for b in bx), bx[0][1] - bx[0][0])

def dims3(k):
    if k in REELLES: return list(REELLES[k])
    if k == "J6": return list(joue_emprise())
    b = M.PIECES[k].box; return sorted((b[1] - b[0], b[3] - b[2], b[5] - b[4]), reverse=True)

# ---- ensembles du tableau des éléments (maquette lot D) -----------------------------------------------------
TIROIRS = {k: (mat, desc, d) for k, mat, desc, d in M.tiroirs()}          # pièces de caisse, indicatives
ENSEMBLES = [
    ("Marches", "marches, contremarches et joues",
     [f"M{i}" for i in range(1, 9)] + [f"CM{i}" for i in range(1, 5)] + ["J3", "J5", "J6"]),
    ("Penderie", "plancher, porte et traverse haute", ["PS", "PSb", "PP", "Tv3"]),
    ("Niches", "N1 à N5 : planchers, cloisons et fonds", ["E7", "E8", "E1", "E2", "CI1", "CI2", "CI3", "CI4", "E6", "CM6", "CM6b", "FN5"]),
    ("Tiroirs", "façades, traverses et caisses", ["T1", "T2", "T3", "Tv1", "Tv2", "CT1", "CT2", "CT3"] + list(TIROIRS)),
    ("C7-C8", "caissons autoporteurs", ["CL2", "CM7", "CM8", "E3", "E4", "E5"]),
    ("Renforts et fixations", "lisses, tasseaux, taquets et platines",
     ["L1", "L2", "L3", "L4", "L5", "LM", "Tm6"] + [k for k, p in M.PIECES.items() if p.grp == "Ta" and k != "Ta14"] + ["FM1", "FM2", "FM3", "TQ1", "PL1", "PL2"]),
    ("Plan de travail", "plan, appuis, pied AP2, taquet et frigo", ["PT", "PTa", "L7", "Tv4", "Tv6", "AP2", "Ta14", "FRIGO"]),
]
ENS_DE = {}
for _nom, _desc, _ids in ENSEMBLES:
    for _k in _ids:
        assert _k not in ENS_DE, f"{_k} dans deux ensembles"
        ENS_DE[_k] = _nom
_manque = [k for k in M.PIECES if k not in ENS_DE and k not in ZONES]
assert not _manque, f"pièces sans ensemble : {_manque}"

# ---- poids estimé (densités supposées) ---------------------------------------------------------------------
DENSITES = [("CP bouleau", 680, "CP bouleau"), ("CP Twin", 510, "CP Twin Okoumé"), ("CP", 450, "autres CP et panneaux"),
            ("P9", 450, "autres CP et panneaux"), ("P6", 450, "autres CP et panneaux"), ("Sapin", 450, "sapin"), ("Acier", 7850, "acier")]

def densite(mat):
    for pre, d, _ in DENSITES:
        if mat.startswith(pre): return d
    return None                                    # « — » : frigo et enveloppes, hors poids

def _aire(poly):
    n = len(poly); return abs(sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n))) / 2

def _poly(k):
    x0, x1, y0, y1, z0, z1 = M.PIECES[k].box; o = M.OBLIQUES[k]; lo = o[1]
    if o[0] == "const": return [(x0, M.pi(x0, lo)), (x1, M.pi(x1, lo)), (x1, y1), (x0, y1)]
    return [(x0, M.pi(x0, lo)), (x1, M.pi(x1, lo)), (x1, M.pi(x1, o[2])), (x0, M.pi(x0, o[2]))]

def volume(k):
    """volume (mm³) : boîte du modèle ; forme réelle pour les pièces obliques ; J6 = somme de ses quatre boîtes ;
    fenêtre de J6, échancrures et entailles non déduites"""
    if k in TIROIRS: a, b, c = TIROIRS[k][2]; return a * b * c
    if k in ZONES: return 0.0
    if k == "J6": return sum((b[1] - b[0]) * (b[3] - b[2]) * (b[5] - b[4]) for b in (M.PIECES[j].box for j in JOUE))
    if k in REELLES: a, b, c = REELLES[k]; return a * b * c
    b = M.PIECES[k].box
    if k in M.OBLIQUES: return _aire(_poly(k)) * (b[5] - b[4])
    return (b[1] - b[0]) * (b[3] - b[2]) * (b[5] - b[4])

def poids(k):
    """kg estimés de la pièce k (0 si hors poids)"""
    mat = TIROIRS[k][0] if k in TIROIRS else M.PIECES[k].mat; d = densite(mat)
    return volume(k) * 1e-9 * d if d else 0.0

def poids_par_ensemble():
    """[(nom, description, kg)] dans l'ordre des ensembles, et total"""
    out = [(nom, desc, sum(poids(k) for k in ids)) for nom, desc, ids in ENSEMBLES]
    return out, sum(x[2] for x in out)

def texte_densites():
    vu, parts = set(), []
    for pre, d, nom in DENSITES:
        if nom in vu: continue
        vu.add(nom); parts.append(f"{nom} {d}kg/m³")
    return ", ".join(parts)
