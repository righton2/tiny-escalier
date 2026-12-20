"""Modèle de pièces de l'escalier Tiny A850 — SOURCE UNIQUE DES COTES (v14).

Repère (mm) : X depuis le mur gauche vers l'est ; Y le long du mur, Y=0 au nez de mezzanine
AU MUR, Y>0 vers le salon (sud), mezzanine/évier à Y<0, paroi SDB à Y=-920 ; Z au-dessus du
plancher fini. Boîte = (x0, x1, y0, y1, z0, z1). Les pièces obliques (M8, E3-E5, TQ1, PL1-PL2)
sont données par leur boîte englobante ; Π : Y = 0,1348·X.
Une décision n'existe que si elle est dans ce fichier. Modifier ici, puis lancer tools/check.py.
"""
from collections import namedtuple
VERSION = 14                      # version du modèle = numéro du PDF « Escalier Tiny - étude complète vN.pdf »
K = 0.1348
def pi(x, off=0): return K * x + off
P = namedtuple("P", "grp mat desc box role")   # groupe, matériau, désignation, boîte, rôle

# Groupes -> gris (hex), hachure ; ils pilotent le générateur
GROUPES = {
 "M": ("#b4b4b4", ""), "J": ("#d6d6d6", ""), "CL": ("#d6d6d6", ""), "CM": ("#e6e6e6", ""), "E": ("#e6e6e6", ""),
 "CI": ("#e6e6e6", ""), "FN": ("#fafafa", ""), "T": ("#d6d6d6", ""), "PP": ("#d6d6d6", ""), "PS": ("#f1f1f1", ""),
 "L": ("#4a4a4a", "////"), "LM": ("#5c5c5c", "////"), "Tv": ("#a6a6a6", "xxxx"), "Tm": ("#c2c2c2", "...."),
 "Ta": ("#dcdcdc", "----"), "FM": ("#2a2a2a", "||||"), "TQ": ("#909090", "++++"), "PL": ("#111111", ""),
 "PT": ("#8d9096", ""), "LL": ("#4a4a4a", "////"), "ENV": ("#f4f4f4", ""),
}

PIECES = {
    'M1': P('M', 'CP bouleau 21', 'Marche', (1050,1250,300,850,204,225), 'Marche du caisson de même numéro'),
    'M2': P('M', 'CP bouleau 21', 'Marche', (850,1050,300,850,429,450), 'Marche du caisson de même numéro'),
    'M3': P('M', 'CP bouleau 21', 'Marche', (650,850,300,850,654,675), 'Marche du caisson de même numéro'),
    'M4': P('M', 'CP bouleau 21', 'Marche', (450,650,300,850,879,900), 'Marche du caisson de même numéro'),
    'M5': P('M', 'CP bouleau 21', 'Marche', (0,450,562.5,850,1104,1125), 'Marche du caisson de même numéro'),
    'M6': P('M', 'CP bouleau 21', 'Marche', (0,450,375,562.5,1329,1350), 'Marche du caisson de même numéro'),
    'M7': P('M', 'CP bouleau 21', 'Marche', (0,450,187.5,375,1554,1575), 'Marche du caisson de même numéro'),
    'M8': P('M', 'CP bouleau 21', 'Marche', (0,450,pi(450,3),187.5,1779,1800), 'Marche du caisson de même numéro'),
    'J3': P('J', 'CP peuplier 15', 'Joue', (450,838,300,315,27,654), 'Joue sous E2 et M3, côté Y 300'),
    'CM1': P('CM', 'CP 12', 'Contremarche / cloison', (1238,1250,300,850,0,204), ''),
    'CM2': P('CM', 'CP 12', 'Contremarche / cloison', (1038,1050,300,850,27,429), ''),
    'CM3': P('CM', 'CP 12', 'Contremarche / cloison', (838,850,300,850,27,654), ''),
    'CM4': P('CM', 'CP 12', 'Contremarche / cloison', (638,650,300,850,666,879), ''),
    'E1': P('E', 'CP 12', 'Étagère', (850,1038,300,850,228,240), 'Plancher de niche N3 (toit de N2)'),
    'E2': P('E', 'CP 12', 'Étagère', (450,650,300,850,654,666), 'Plancher de niche N4'),
    'E7': P('E', 'P9', 'Plancher de niche', (1050,1238,300,850,27,36), 'Plancher N1 / N2'),
    'E8': P('E', 'P9', 'Plancher de niche', (850,1038,300,850,27,36), 'Plancher N1 / N2'),
    'CI1': P('CI', 'CP 12', 'Cloison intermédiaire de niche', (1050,1238,569,581,36,204), 'Une par niche'),
    'CI2': P('CI', 'CP 12', 'Cloison intermédiaire de niche', (850,1038,569,581,36,228), 'Une par niche'),
    'CI3': P('CI', 'CP 12', 'Cloison intermédiaire de niche', (850,1038,569,581,240,429), 'Une par niche'),
    'CI4': P('CI', 'CP 12', 'Cloison intermédiaire de niche', (450,638,569,581,666,879), 'Une par niche'),
    'T1': P('T', 'CP peuplier 15', 'Façade de tiroir', (452,836,835,850,30,245), ''),
    'T2': P('T', 'CP peuplier 15', 'Façade de tiroir', (452,836,835,850,248,463), ''),
    'T3': P('T', 'CP peuplier 15', 'Façade de tiroir', (452,836,835,850,466,651), ''),
    'J5': P('J', 'CP peuplier 15', 'Joue', (435,450,562.5,835,27,1104), 'Joue sous M5, côté nord'),
    'J6': P('J', 'CP peuplier 15', 'Joue unique en gradins C6-C8', (435,450,375,562.5,27,1329), 'Ex J6+J7+J9+J8 en une pièce (20/12) ; zone J6 : fenêtre Y 390–535,5 × Z 1117–1314'),
    'J7': P('J', 'CP peuplier 15', 'Zone de J6 (boîte de contrôle)', (435,450,250,375,27,1554), 'Zone basse de la joue unique J6 (jusqu\'au sol)'),
    'CL2': P('CL', 'CP peuplier 15', 'Cloison nord de C7', (0,435,250,265,27,1554), 'Au sol ; entaille 27×70 pour FM2 ; étayée au montage (D08)'),
    'CM7': P('CM', 'CP 12', 'Contremarche / cloison', (0,435,363,375,1102,1554), ''),
    'E6': P('E', 'CP 12', 'Étagère', (27,435,363,562.5,1090,1102), 'Étagère de penderie, sur Ta12 et Ta13'),
    'CM6': P('CM', 'CP 12', 'Contremarche / cloison', (27,435,550.5,562.5,1102,1329), ''),
    'FN5': P('FN', 'P6', 'Fond de N5', (21,27,375,550.5,1104,1284), 'Collé D3, sans vis'),
    'PP': P('PP', 'CP peuplier 15', 'Porte de penderie', (27,448,835,850,30,1101), '3 paumelles sur FM3'),
    'PS': P('PS', 'P9', 'Plancher de penderie', (0,435,265,805,27,36), 'Échancrure pour FM3 (PS + PSb)'),
    'J8': P('J', 'CP peuplier 15', 'Zone de J6 (boîte de contrôle)', (435,450,63,187.5,900,1779), 'Zone haute de la joue unique J6 (sur le plan, sous M8)'),
    'J9': P('J', 'CP peuplier 15', 'Zone de J6 (boîte de contrôle)', (435,450,187.5,250,900,1554), 'Zone intermédiaire de la joue unique J6 (sur le plan)'),
    'E3': P('E', 'CP 12', 'Étagère', (0,435,pi(435,3),250,1110,1122), 'E3-E5 coupées au nez (Π+3)'),
    'E4': P('E', 'CP 12', 'Étagère', (0,435,pi(435,3),250,1332,1344), 'E3-E5 coupées au nez (Π+3)'),
    'E5': P('E', 'CP 12', 'Étagère', (0,435,pi(435,3),187.5,1554,1566), 'E3-E5 coupées au nez (Π+3)'),
    'CM8': P('CM', 'CP 12', 'Contremarche / cloison', (0,435,175.5,187.5,1566,1779), ''),
    'L1': P('L', 'Sapin 27×45', 'Lisse de sol', (450,1238,300,345,0,27), 'Vis 5×70 dans le plancher'),
    'L2': P('L', 'Sapin 27×45', 'Lisse de sol', (836,1238,805,850,0,27), 'Un seul tronçon sous CM3 à CM1, rien sous T1 (D03 option C) ; vis 5×70 dans le plancher'),
    'L3': P('L', 'Sapin 27×45', 'Lisse de sol', (72,450,805,850,0,27), 'Vis 5×70 dans le plancher'),
    'L4': P('L', 'Sapin 27×45', 'Lisse de sol', (72,435,250,295,0,27), 'Vis 5×70 dans le plancher'),
    'L5': P('L', 'Sapin 27×45', 'Lisse de sol', (405,450,295,805,0,27), 'Vis 5×70 dans le plancher'),
    'LM': P('LM', 'Sapin 27×45', 'Lisse murale de sol', (27,72,250,850,0,27), "S'arrête à Y 250 (frigo)"),
    'Tv1': P('Tv', 'Sapin 27×30', 'Traverse de tiroir', (450,838,808,835,624,654), 'Option A (jeu 3 sur T3)'),
    'Tv2': P('Tv', 'Sapin 27×30', 'Traverse de tiroir', (638,665,315,808,624,654), 'Option A (jeu 3 sur T3)'),
    'Tv3': P('Tv', 'Sapin 27×45', 'Traverse haute de penderie', (0,435,808,835,1059,1104), ''),
    'Tm6': P('Tm', 'Sapin 27×45', 'Tasseau mural', (0,27,375,550.5,1284,1329), 'Seul tasseau mural (vis F14-F15 dans V1)'),
    'Ta1': P('Ta', 'Sapin 15×18', 'Taquet', (0,435,235,250,1092,1110), 'Porte E3, côté CL2'),
    'Ta2': P('Ta', 'Sapin 18×18', 'Taquet', (417,435,62,235,1092,1110), 'Porte E3, côté J8/J9'),
    'Ta3': P('Ta', 'Sapin 15×18', 'Taquet', (0,435,235,250,1314,1332), 'Porte E4, côté CL2'),
    'Ta4': P('Ta', 'Sapin 18×18', 'Taquet', (417,435,62,235,1314,1332), 'Porte E4, côté J8/J9'),
    'Ta5': P('Ta', 'Sapin 18×18', 'Taquet', (417,435,62,187.5,1536,1554), 'Porte E5, côté J8'),
    'Ta6': P('Ta', 'Sapin 18×18', 'Taquet', (0,18,6,187.5,1536,1554), 'Porte E5, côté mur'),
    'Ta7': P('Ta', 'Sapin 18×18', 'Taquet', (450,468,315,808,636,654), 'Porte E2'),
    'Ta8a': P('Ta', 'Sapin 18×18', 'Taquet', (450,468,318,569,861,879), 'Porte M4'),
    'Ta8b': P('Ta', 'Sapin 18×18', 'Taquet', (450,468,581,835,861,879), 'Porte M4'),
    'Ta9a': P('Ta', 'Sapin 18×18', 'Taquet', (1050,1068,300,569,186,204), 'Porte M1'),
    'Ta9b': P('Ta', 'Sapin 18×18', 'Taquet', (1050,1068,581,835,186,204), 'Porte M1'),
    'Ta10a': P('Ta', 'Sapin 18×18', 'Taquet', (850,868,300,569,411,429), 'Porte M2'),
    'Ta10b': P('Ta', 'Sapin 18×18', 'Taquet', (850,868,581,835,411,429), 'Porte M2'),
    'Ta11': P('Ta', 'Sapin 18×18', 'Taquet', (27,435,375,393,1311,1329), 'Porte M6'),
    'Ta12': P('Ta', 'Sapin 18×18', 'Taquet', (417,435,363,562.5,1072,1090), 'Porte E6, côté J6'),
    'Ta13': P('Ta', 'Sapin 18×18', 'Taquet', (27,45,400,562.5,1072,1090), 'Porte E6, côté FM1'),
    'Ta14': P('Ta', 'Sapin 18×18', 'Taquet', (450,638,300,318,861,879), 'Cadrage de N4 ; Tv4 bute dessus (positionnement), l\'appui est AP2'),
    'FM1': P('FM', 'Sapin 27', 'Tasseau de fixation murale', (0,27,400,800,1020,1104), "Vissé dans l'ossature (F1-F13)"),
    'FM2': P('FM', 'Sapin 27', 'Tasseau de fixation murale', (0,27,0,400,975,1045), "Vissé dans l'ossature (F1-F13)"),
    'FM3': P('FM', 'Sapin 27', 'Tasseau de fixation murale', (0,27,805,850,0,1059), "Vissé dans l'ossature (F1-F13)"),
    'TQ1': P('TQ', 'Sapin 27×45', 'Tasseau sous M8', (30,420,pi(30,3),pi(420,30),1734,1779), 'Collé D3 + 4 vis 4×60'),
    'FRIGO': P('ENV', '—', 'Frigo Beldeko 595×545×818', (55,600,-345,250,0,818), 'Environnement (notice reçue 16/12)'),
    'CT1': P('ENV', '—', 'Enveloppe de caisse de tiroir', (463,825,335,835,40,215), 'Contrôle de collision seulement'),
    'CT2': P('ENV', '—', 'Enveloppe de caisse de tiroir', (463,825,335,835,258,433), 'Contrôle de collision seulement'),
    'CT3': P('ENV', '—', 'Enveloppe de caisse de tiroir', (463,825,335,835,476,621), 'Contrôle de collision seulement'),
    'PSb': P('PS', 'P9', 'Plancher de penderie', (27,435,805,835,27,36), 'Échancrure pour FM3 (PS + PSb)'),
    'CM6b': P('CM', 'CP 12', 'Contremarche / cloison', (0,27,550.5,562.5,1104,1329), ''),
    'PL1': P('PL', 'Acier 40×3', 'Platine droite', (25,65,pi(25),pi(65,3),1740,1990), 'Dans le canal [Π, Π+3]'),
    'PL2': P('PL', 'Acier 40×3', 'Platine droite', (385,425,pi(385),pi(425,3),1740,1990), 'Dans le canal [Π, Π+3]'),
    'PT': P('PT', 'CP Twin Okoumé CTBX 18', 'Plan de travail', (0,600,-920,250,882,900), 'Une pièce en L avec PTa'),
    'PTa': P('PT', 'CP Twin Okoumé CTBX 18', 'Avancée du plan', (450,600,250,300,882,900), 'Contre le chant de M4 (W1/W2)'),
    'L7': P('LL', 'Sapin 45×27 plat', 'Lisse arrière du plan', (0,45,-950,223,855,882), 'Vis dans MC1 et MC2 ; encoche dans la cloison SDB'),
    'Tv4': P('Tv', 'Sapin 27×45 sur chant', 'Rail avant du plan', (573,600,-920,300,837,882), 'Appui à Y 300 : pied AP2 ; bute sur Ta14 (positionnement)'),
    'AP2': P('Tv', 'Sapin 27×45', 'Pied sous Tv4', (555,600,263,290,0,837), 'D07 validé 16/12 : pied visible dans l\'interstice Y 250–300'),
    'Tv6': P('Tv', 'Sapin ≈ 27×27', 'Appui du plan sur CL2', (0,435,223,250,855,882), 'Collé et vissé sur CL2'),
}

# Paires en contact ou faux positifs admis au contrôle de collision
ADMIS = {frozenset(p) for p in (("CL2", "FM2"), ("TQ1", "PL1"), ("TQ1", "PL2"))}
# Pièces sans effet dans la zone du plan (convention de comptage : 85 avec, 83 sans)
PLATINES = ("PL1", "PL2")
ENVIRONNEMENT = ("FRIGO", "CT1", "CT2", "CT3")        # frigo + enveloppes de caisses de tiroirs
PLAN_DE_TRAVAIL = ("PT", "PTa", "L7", "Tv4", "Tv6", "AP2")
# Non géométrisés (OUVERT) : Tv5 (reprise sous J8/J9, V16), AP1 (appui côté évier, V16-V17), meuble cuisine (KC1-KC7)

# Évier (D15 reliquat + D19, relevé de Henri 19-20/12, VALIDÉ 20/12) : hors PIECES (le plan PT reste une boîte ; découpe et rainure = données)
# Évier 757 × 450 posé sur le plan ; bac 437 côté cloison SDB, égouttoir (paillasse) 320 côté frigo ; profondeur du bac 250, paillasse sans profondeur.
# Jeu de 40 contre la cloison SDB (= jeu avant de 40 au chant du plan, X 560 → 600). Appui du rebord : 12 mm tout autour (découpe = contour − 12 par côté).
# Découpe traversante sous le bac seulement ; sous la paillasse : rainure en U (languette), fermée sur 3 côtés, bord extérieur = ligne de découpe.
EVIER = dict(
    contour=(110, 560, -880, -123),            # X, Y du rebord (757 en Y × 450 en X)
    appui=12,                                  # bande d'appui du rebord sur le plan
    bac_y=(-880, -443), egouttoir_y=(-443, -123),   # bac 437 / égouttoir 320
    decoupe=(122, 548, -868, -455),            # traverse le plan : 426 en X × 413 en Y
    bac_profondeur=250, bac_z=(650, 882),      # dessous du bac ≈ Z 650 (rebord et paroi négligés) ; 232 sous le dessous du plan
    rainure=dict(x=(122, 548), y=(-455, -135), forme="U fermé sur 3 côtés",
                 largeur="épaisseur de la languette + 1,5 (à relever)", profondeur="hauteur de la languette + 1 (à relever)"),
    robinet=dict(x=75, y=-661.5, percage=35, hauteur=300, socle_max=60, dessous_max=56),   # y = axe du bac ; socle et dessous = enveloppes admissibles
)

# Mezzanine (référence, hors contrôle de collision)
MEZZANINE = dict(
    plancher_poly=[(0, 0), (2300, 310), (2300, -920), (0, -920)], plancher_z=(2016, 2030),
    rive_z0=1905, S1_ep=35, S1_poly=[(0, 0), (2300, 310), (2300, 275), (0, -35)], S1_z=(1934, 2016),
    R1=dict(y=(-160, 400), z=(1980, 2060)))

# Ossature du mur gauche (schéma de Henri du 11/12/2026, recalé sur son relevé D02 du 17/12, corrigé les 19 et 20/12 ; AUTORITAIRE) : (désignation, y0, y1, z0, z1, section, rôle)
OSSATURE = {
 "LB":  ("Lisse basse", -920, 1000, 0, 15, "15 en Z", "pose sur le plancher, affleure le mur"),
 "V1":  ("Montant", 400, 435, 15, 2775, "35 en Y × 80 en X", "F1, F14-F15"),
 "V2":  ("Montant haut", 750, 830, 2145, 2775, "80 en Y", ""),
 "V3":  ("Montant, jambage nord de Fen-S", 838, 873, 15, 2145, "35 en Y × 80 en X", "F10-F13"),
 "TR1": ("Traverse haute", 435, 838, 2110, 2145, "35 en Z", ""),
 "TR2": ("Traverse", 435, 838, 1015, 1051, "36 en Z × 80 en X", "F2-F5"),
 "TR3": ("Traverse", -160, 400, 977, 1015, "38 en Z × 80 en X", "F6-F9"),
 "TR4": ("Traverse basse de Fen-S", 873, 1428, 1187, 1222, "35 en Z", "se prolonge côté salon"),
 "TR5": ("Traverse haute de Fen-S", 873, 1428, 1695, 1730, "35 en Z", "se prolonge côté salon"),
 "R1":  ("Traverse de mezzanine", -160, 400, 1980, 2060, "80 en Z", "porte la mezzanine"),
 "MC1": ("Montant côté cuisine", -195, -160, 15, 2775, "35 en Y × 80 en X", "vis de L7"),
 "MC2": ("Montant de rive côté SDB", -950, -915, 15, 2775, "35 en Y × 80 en X", "vis de L7 ; jambage droit de Fen-C ; 30 dans la cloison"),
 "TR6": ("Traverse basse de Fen-C", -915, -195, 1187, 1222, "35 en Z", ""),
 "TR7": ("Traverse haute de Fen-C", -915, -195, 1736, 1771, "35 en Z", ""),
 "TR8": ("Traverse haute côté cuisine", -915, -195, 2145, 2180, "35 en Z", ""),
}
FENETRES = {"Fen-C": (-915, -195, 1222, 1736), "Fen-S": (867, 1428, 1222, 1695)}   # (y0, y1, z0, z1), plan du mur X<0
PLAFOND_Z = 2775

# Fixations : (réf, type de vis, quantité, élément, fixé sur, note)
FIXATIONS = [
 ("F1", "5×80", 1, "FM1", "V1", "Y 417, Z 1037"),
 ("F2-F5", "5×80", 4, "FM1", "TR2", "Y 500, 600, 700, 790 ; Z 1037"),
 ("F6-F9", "5×80", 4, "FM2", "TR3", "Y 60, 160, 260, 360 ; Z 997"),
 ("F10-F13", "5×80", 4, "FM3", "V3", "Y 844 ; Z 200, 450, 700, 950"),
 ("F14-F15", "5×80", 2, "Tm6", "V1", "Y 417 ; Z 1295, 1318 ; + colle D3"),
 ("L7", "5×80", 4, "L7", "MC1, MC2", "2 par montant, positions à définir (V21)"),
 ("M5-FM1", "4×40", 3, "M5", "FM1", "Y 600, 700, 790 ; + colle D3"),
 ("TQ1-M8", "4×60", 4, "TQ1", "M8", "X 100, 190, 280, 350 ; par le dessous ; + colle D3"),
 ("PL-haut", "4×30", 4, "PL1, PL2", "S1", "Z 1955 et 1980 ; 2 par platine"),
 ("PL-bas", "4×25", 4, "PL1, PL2", "TQ1", "Z 1752 et 1768 ; 2 par platine"),
 ("W1-W2", "4×50", 2, "PTa", "M4", "en biais ≈ 17°, X 500 et 560, Y ≈ 280 ; + colle PU (V3)"),
 ("Tv2-Tv1", "4×50", 1, "Tv2", "Tv1", "about collé et vissé (≥ 1)"),
 ("LM", "5×70", 5, "LM", "plancher", "Y 300, 420, 540, 660, 780"),
 ("L1", "5×70", 5, "L1", "plancher", "X 500, 700, 900, 1100, 1225"),
 ("L2", "5×70", 3, "L2", "plancher", "X 900, 1100, 1225"),
 ("L3", "5×70", 3, "L3", "plancher", "X 130, 260, 390"),
 ("L4", "5×70", 3, "L4", "plancher", "X 130, 255, 380"),
 ("L5", "5×70", 4, "L5", "plancher", "Y 350, 470, 590, 710"),
 ("PP", "paumelle de surface", 3, "PP", "FM3", "Z 180, 565, 950"),
]

# Pièces obliques (vue de dessus) : bord bas = Π + off0 ; bord haut = constante y1 de la boîte ('const')
# ou Π + off1 ('pente'). Les autres vues utilisent la boîte englobante.
OBLIQUES = {
 "M8": ("const", 3), "E3": ("const", 3), "E4": ("const", 3), "E5": ("const", 3),
 "TQ1": ("pente", 3, 30), "PL1": ("pente", 0, 3), "PL2": ("pente", 0, 3),
}

# ---- Données complémentaires v14 (pour les plans et tableaux) -----------------------------------------
# Points de vis de fixation murale : (réf, Y, Z, cible, élément)
FPOINTS = [("F1", 417, 1037, "V1", "FM1")] + [(f"F{i+2}", y, 1037, "TR2", "FM1") for i, y in enumerate((500, 600, 700, 790))] + \
          [(f"F{i+6}", y, 997, "TR3", "FM2") for i, y in enumerate((60, 160, 260, 360))] + \
          [(f"F{i+10}", 844, z, "V3", "FM3") for i, z in enumerate((200, 450, 700, 950))] + \
          [("F14", 417, 1295, "V1", "Tm6"), ("F15", 417, 1318, "V1", "Tm6")]
# Vis de sol (vue de dessus) : (X, Y) ; 5×70 dans le plancher
SOLVIS = [(49.5, y) for y in (300, 420, 540, 660, 780)] + [(x, 322.5) for x in (500, 700, 900, 1100, 1225)] + \
         [(x, 827.5) for x in (900, 1100, 1225)] + [(x, 827.5) for x in (130, 260, 390)] + \
         [(x, 272.5) for x in (130, 255, 380)] + [(427.5, y) for y in (350, 470, 590, 710)]
TQ1_VIS_X = (100, 190, 280, 350)           # 4×60 par le dessous, au milieu du bandeau [Π+3, Π+30]
M5_VIS = [(13.5, y) for y in (600, 700, 790)]     # 4×40 dans FM1, à l'axe du tasseau (X, Y)
W_VIS = [(500, 280), (560, 280)]                  # 4×50 en biais W1/W2 (X, Y ≈)
# Caissons (h, l, p) : C1…C8
CAISSONS = [("C1", 225, 550, 200, "niche N1"), ("C2", 450, 550, 200, "niches N2 (bas), N3 (haut)"),
            ("C3", 675, 550, 200, "tiroirs T1-T3, niche N4"), ("C4", 900, 550, 200, "tiroirs T1-T3, niche N4"),
            ("C5", 1125, 287.5, 450, "penderie P"), ("C6", 1350, 187.5, 450, "penderie P, niche N5"),
            ("C7", 1575, 187.5, 450, "étagères E3-E4 ; bas de la penderie"), ("C8", 1800, 187.5, 450, "étagères E3-E4, E5")]
# Niches N1–N4 : (X, Z intérieur, bas, haut, gauche, droite, CI)
NICHES = [("N1", "1050–1238", "36–204", "E7", "dessous M1", "CM2", "CM1", "CI1"),
          ("N2", "850–1038", "36–228", "E8", "E1", "CM3", "CM2", "CI2"),
          ("N3", "850–1038", "240–429", "E1", "dessous M2", "CM3", "CM2", "CI3"),
          ("N4", "450–638", "666–879", "E2", "dessous M4", "J5-J6", "CM4", "CI4")]
# Ancrage unique de chaque astérisque de vigilance : référence de chapitre du PDF
ANCRES = {"V5": "1.1", "V8": "1.1", "V14": "1.1", "V24": "2.1", "V10": "3.1", "V12": "3.2", "V13": "3.2",
          "V3": "3.4", "V6": "3.4", "V9": "3.4", "V11": "3.4", "V21": "3.4", "V25": "4.1",
          "V1": "4.2", "V2": "4.2", "V4": "4.2", "V7": "4.2", "V16": "4.6", "V17": "4.6", "V18": "4.6",
          "V19": "4.6", "V20": "4.6", "V23": "4.6", "V26": "4.7", "V22": "6", "V15": "6"}
# Tiroirs (caisses) : enveloppes CT1-CT3 ; pièces indicatives (2 flancs, arrière, fond) — épaisseurs hypothèses

def collisions():
    """(nb de boîtes, collisions hors paires admises) ; recouvrement strictement positif sur les 3 axes"""
    import itertools
    B = {k: p.box for k, p in PIECES.items()}; bad = []
    for a, b in itertools.combinations(B, 2):
        d = [min(B[a][2*i+1], B[b][2*i+1]) - max(B[a][2*i], B[b][2*i]) for i in range(3)]
        if all(x > 0 for x in d) and frozenset((a, b)) not in ADMIS: bad.append((a, b))
    return len(B), bad

def tiroirs():
    """12 pièces de caisses de tiroir (indicatif, déduites des enveloppes CT1-CT3 ; épaisseurs = hypothèses)"""
    out = []
    for i, ct in enumerate(("CT1", "CT2", "CT3"), 1):
        x0, x1, y0, y1, z0, z1 = PIECES[ct].box; h = z1 - z0
        out += [(f"T{i}-flanc a", "CP 12 (hyp.)", "Flanc de caisse", (y1 - y0, h, 12)), (f"T{i}-flanc b", "CP 12 (hyp.)", "Flanc de caisse", (y1 - y0, h, 12)),
                (f"T{i}-arrière", "CP 12 (hyp.)", "Arrière de caisse", (x1 - x0 - 24, h, 12)), (f"T{i}-fond", "CP 6 (hyp.)", "Fond de caisse", (y1 - y0, x1 - x0, 6))]
    return out
