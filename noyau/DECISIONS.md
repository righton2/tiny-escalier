# Décisions en attente — Escalier Tiny (v14, 14/12/2026)
*Une ligne = une décision ou action = un chat. Ordre = ordre de déblocage. Chaque résultat est écrit dans `model/model.py` ou le noyau, contrôlé par `check.py`, puis poussé **après accord d'Henri**. Cotes : `model/model.py` prévaut. Pages « p. » = rendu de test v14 d'avant le lot D (53 p.) ; le PDF compte maintenant 51 p. : à remettre à jour à la relecture finale (D21). Importance : ●●● bloque la structure ou la sécurité · ●● bloque une découpe ou un achat · ● confort, forme.*

## Suivi
| # | Décision ou action | Dépend de | Imp. | Pages | État |
|---|---|---|---|---|---|
| | **A. Relevés sur place (tu mesures, le chat corrige le modèle)** | | | | |
| D01 | Cotes mezzanine et S1 (V8) | — | ●●● | 4, 14, 19, 48 | FAIT (16/12) ; reste le contrôle des vis hautes 4×30 dans S1 de 35 |
| D02 | Relevé ossature, fenêtres, plancher (V24, V13) | — | ●●● | 11-13, 17, 49 | FAIT (17/12), corrigé les 19 et 20/12 |
| | **B. Trancher les décisions** | | | | |
| D03 | Tiroir T1 et lisse L2 (V25) | — | ●● | 22, 49 | FAIT (20/12) : option C, L2 raccourcie X 836–1238 |
| D04 | Liaison M4/plan : W1, W2 à 17° (V3) | — | ●● | A 19-20, C 7, 10, 12, D 5 | FAIT (20/12) : option A, vis en biais 17° + colle PU |
| D05 | Panneau LM et frigo Beldeko : données (V23, V18) | — | ●● | 32-33, 49 | FAIT (16/12) |
| D06 | Finition du plan (V22, V19) | — | ●● | 32, 46, 49 | À FAIRE |
| D07 | Appui avant de Tv4 : pied visible AP2 (V17) | D05 | ●●● | 18-19, 32-33, 48 | FAIT (16/12) ; reste vis du pied et rail (voir fiche) |
| D08 | Tenue de CL2 posée seule | — | ●●● | 6, 9, 46 | FAIT (17/12) : étai de montage |
| D09 | Convention « 85 boîtes » | — | ● | 4, 26-31, 53 | À FAIRE |
| D10 | Platines : vis basses et dépassement (V6, V5) | D01 | ●● | 19-20, 48 | À FAIRE |
| D11 | Vis de Tm6 (V10) | D02 | ●● | 15-16, 48 | À FAIRE |
| D12 | Planchers des niches N1/N2 (V1) | — | ●● | 23, 48 | À FAIRE |
| D13 | Linteau de J6 (V7) | — | ●● | 23, 48 | À FAIRE |
| D14 | Porte PP : paumelles et jeu (V9) | — | ●● | 20, 22, 48 | À FAIRE |
| D29 | Erreurs et incohérences à corriger (liste du 17/12) | — ; point 10-11 : D02 | ●●● | — | FAIT (14 points sur 14, 17/12) |
| | **C. Meuble cuisine, AP1, Tv5** | | | | |
| D15 | Évier, Fen-C, réseaux (KC1, KC2, KC7) | D02 | ●●● | 34-35 | FAIT (17/12) ; restent cotes de l'évier et robinet (voir fiche) |
| D16 | Structure et façade du meuble (KC3, KC4) | D15 | ●● | 34-35 | FAIT (18/12) : cadre sapin et deux portes ; reste la géométrisation (D19) |
| D17 | Crédence (KC6) | D15, D06 | ● | 34-35 | À FAIRE |
| D18 | Position d'AP1 (KC5) | D05, D16 | ●●● | 33-35 | À FAIRE |
| D19 | Géométriser meuble, AP1, Tv5 ; charges (V16) | D07, D15-D18 | ●●● | 32-35, 48 | À FAIRE |
| D20 | Fixation de L7 (V21) | D02, D19 | ●●● | 20, 32-33, 48 | À FAIRE |
| | **D. Finalisation** | | | | |
| D21 | Mise en page : lots A à D, puis relecture finale | lots : A, B, C faits, D à faire ; relecture : D01-D20 | ●● | 1, 5-10, 13-14, 18-19 | À FAIRE |
| D22 | Débit réel et épaisseurs des tiroirs | D21 | ●● | 36-45 | À FAIRE |
| D23 | Relecture croisée par ton collègue | D22 | ●● | tout | À FAIRE |
| D24 | Jalon v15 | D23 | ● | — | À FAIRE |
| D25 | PDF final (feu vert) | D24 | ●●● | tout | À FAIRE |
| D27 | Découpage du PDF en 4 documents (`gen/reg.py` : VOLS) | — | ● | tout | FAIT (17/12) |
| D28 | Document C : fiches de fabrication et de pose, une par étape | D01-D20, D27 | ●●● | C | À FAIRE (avant D23) |
| | **E. Reporté** | | | | |
| D26 | Garde-corps (V15) | à voir plus tard | ●●● | 7, 46, 48 | REPORTÉ |

Bloc B : sans dépendance sauf D07, D10, D11 ; à prendre si un relevé n'est pas possible tout de suite.

## Fiches

**D01 — Mezzanine et S1 (FAIT 16/12, relevé au mètre par Henri).** Dessus du plancher 2030 ; CP 14 (dessous 2016) ; dessous de S1 1934 ; épaisseur de S1 en Y **35** (et non 80) ; rive au mur 1905. Modèle : `MEZZANINE` (plancher_z 2016-2030, S1_z 1934-2016, S1_ep 35, S1_poly recalculé). Conséquences : dernière contremarche 230 inchangée ; vis hautes des platines (Z 1955, 1980) à 21 du bord bas de S1 ; **vis 4×30 dans 35 d'épaisseur : 4×30 moins 3 de platine = 27 dans le bois, réserve ≈ 8 mm : 4×30 conservées, à contrôler au montage**.

**D02 — Ossature (FAIT 17/12, relevé de Henri intégré ; corrigé le 19/12).** Acquis 16/12 : pas de parement derrière l'escalier (lambris peuplier ailleurs) ; pare-vapeur agrafé et scotché (face de l'ossature = X 0) ; crédence PVC 5 côté cuisine. **Relevé 17/12 :** MC2 (35 dont 5 visibles, 30 dans la cloison SDB à découper, pas de tuyau) ; MC1, V1, V3, TR2, TR3 recalés, bois 35 × 80 ; Fen-C Y −915→−200 (D2 : 5 / 720, relevé du 19/12 ; MC1 de 720 à 755, soit Y −200 → −165), Z 1222→1736 ; Fen-S Y 867→1428, Z 1222→1695 (cotes → `OSSATURE`, `FENETRES`, traverses TR4-TR7 recalées sur les ouvertures) ; les deux fenêtres ouvrantes en bascule du haut vers le bas (charnières sur le cadre bas) ; sol de niveau, mur d'aplomb ; plancher peuplier 24 sur solives non localisées (V13 reste ouverte) ; S1 touche le mur à Y 0 (A5, conforme). **Relevé 18/12 (fiche de relevés) :** B1 = TR3 Z 977→1015 (38), B2 = TR2 Z 1015→1051 (36) (avant : 977→1013 et 1013→1051). F10-F13 recalées à Y 842,5. **Relevé 19/12 (fiche D02 remplie, corrections de Henri) :** A1 0 / 5 (MC2, 5 visibles après la cloison à Y −920) ; A2 720 / 755 (MC1, Y −200 → −165) ; A3 1319 / 1354 (V1, Y 399 → 434) ; A4 1753 / 1788 (V3, Y 833 → 868) ; sections 35 × 80 pour MC1, V1, V3 ; traverses B1 (TR3) 38 × 80 et B2 (TR2) 36 × 80 ; Fen-C 5 / 720 (715 de large) ; **aucune saillie** du cadre ni tablette de Fen-S côté escalier (annule « saillie 35 ») ; fenêtres ouvrantes vers l'intérieur ; plancher peuplier 24 sans revêtement ; sol de niveau et mur d'aplomb, écart nul. Extrémités des traverses TR1-TR3 et de R1 recalées sur les faces des montants. **Relevé 20/12 (fiche D02, nouvelles corrections de Henri ; annule et remplace A2-A4 et Fen-C du 19/12) :** A2 725 / 760 (MC1, Y −195 → −160) ; A3 1320 / 1355 (V1, Y 400 → 435) ; A4 1758 / 1793 (V3, Y 838 → 873) ; Fen-C 5 / 725 = **720 de large** (et non 715), Y −915→−195 ; TR1-TR3, R1, TR4-TR8 recalées sur les nouvelles faces ; F10-F13 passent à Y 844 (milieu du recouvrement FM3/V3, 838-850) ; **Fen-S (Y 867) non modifiée : à trancher** (V3 finit maintenant à 873). **Reste ouvert :** solives (V13). Débloque D11, D15, D20.

**D03 — T1 / L2 (FAIT 20/12 : option C).** **Décision d'Henri 20/12 (VALIDÉE) :** L2 raccourcie à un seul tronçon X 836–1238 ; vis de sol X 900, 1100, 1225 (5×70 : 25 → 23) ; T1 inchangé. Vérifié au modèle : seuls CM1-CM3, E7, E8, L3 touchent L2 (tous en X ≥ 836) ; rien ne repose sur L2 entre X 450 et 836. Reste : V4 (poussée latérale en X avant collage), V13. Contexte : T1 maintenu (12/12). Problème : L2 passe sous la façade et le fond avec très peu de jeu. Options : A entailler L2 · B façade T1 raccourcie de 5 par le bas et caisse remontée de 5 · C L2 raccourcie à X 836–1238 · (ou vérification à blanc sans changement). Enjeu : tiroir qui frotte. Conséquence : débit de L2 ou des pièces de T1.

**D04 — W1/W2 (FAIT 20/12 : option A).** Contexte : PTa (150 × 50 × 18, X 450–600, Y 250–300, Z 882–900) bute sur le chant de M4 (bouleau 21, Y 300, Z 879–900) ; colle PU sur 18 des 21 (≈ 2 700 mm²). **Décision d'Henri 20/12 (VALIDÉE) :** W1 (X 500) et W2 (X 560) = 1 vis 4×50 chacune en biais ≈ 17° depuis le dessus de PTa (Y ≈ 280) + colle PU. Géométrie : passage au chant Z ≈ 894, pointe Y ≈ 328 / Z ≈ 885, marge 6,4 sous M4 (≈ 4,7 à ±2° ; 3,1 à 21°, limite) ; ≈ 21 d'axe dans PTa, ≈ 29 dans M4 ; ellipse de tête ≈ 27 mm à boucher. Aucune collision (Ta14, Tv4, AP2). Options écartées : colle PU seule (repli v9), vis par le dessous. Précisions proposées : avant-trou Ø 2,5 dans M4, trou de passage dans PTa, gabarit d'angle, chant de PTa côté M4 brut ou poncé ; serrage en dernier à la pose de PT (phase 4). Reste : essai de perçage sur chute de CP bouleau 21 (V3 reste À VÉRIFIER). Modèle et pages inchangés (`W_VIS`, tableau 3.4, vue 3.2) ; texte de V3 précisé. Pages (rendu v14.78) : A 19-20, C 7, 10, 12, D 5.

**D05 — Panneau LM et frigo Beldeko (FAIT 16/12).** Panneau : LM réf. 65508716, CP okoumé 18, 2500 × 1220, densité 510, 27,45 kg ; DoP Malvaux : module de flexion 3 340 N/mm², résistance 23,5 N/mm² (sens //). Plan ≈ 6,4 kg : aucune révision de L7, Tv4, Tv5, Tv6 due au poids ; flèche du plan entre L7 et Tv4 ≈ 1,1 mm sous 200 kg/m², ≈ 4,3 mm sous 100 kg concentrés (largeur d'appui 400 : hypothèse). Frigo : Beldeko 595 × 545 × 818, ventilation frontale, sans façade décor ; niche de la notice (600 × ≥ 550 × 820-900) respectée ; jeu 64 sous le plan, 19 sous Tv4 (sur chant, D07), 37 sous L7, Tv5 et Tv6. Reste à vérifier (V18) : socle dégagé, prise accessible, charnière côté évier ; (V23) : épaisseur réelle à la réception, DoP = produit LM.

**D06 — Finition.** Options : A époxy + PU bi-composant (recommandée) · B stratifié compact collé · C vernis marine. Enjeu : noyau peuplier sensible à l'eau (découpe d'évier, chants). Conséquence : achat, poids, épaisseur (B).

**D07 — Appui avant de Tv4 (FAIT 16/12 : pied visible AP2).** Contexte : rail avant plat (27) au-dessus du frigo, jeu sous Tv4 de 37 ; Tv4 bute sur Ta14 mais n'y repose pas (la charge ≈ 55 kg ne passait que par des vis dans un taquet 18×18 collé). Quatre solutions comparées (schéma du 16/12) : about sur Ta14, équerre cachée (traction dans le CP de M4), cornière, **pied visible (retenu)**. Décision : **AP2** = pied sapin 27×45, X 555–600, Y 263–290, Z 0–837, dans l'interstice Y 250–300, à peindre comme l'escalier ; Ta14 reste en cadrage de N4 et en butée de positionnement. Charge critique de flambement ≈ 1 t pour ≈ 55 kg. Modèle : 85 boîtes (83 sans PL1/PL2), V16 et V17 réécrites. **Rail Tv4 sur chant 27×45 (VALIDÉ 16/12)** : X 573–600, Z 837–882, jeu 19 au frigo, flèche divisée par ≈ 2,8 (≈ 2,7 mm sous 100 kg contre ≈ 7,6 à plat, indicatif) ; dégagement de la notice à confirmer (V18). **Reste à décider :** vis de liaison haute (sous Tv4) et basse (sol : dépend du plancher, D02).

**D08 — CL2 (FAIT 17/12 : étai de montage, option A).** Contexte : au sol, posée en premier (phase 4), porte Tv6. Problème : tenue avant liaison non vérifiée. Décision d'Henri : étai de montage (tasseaux de chantier au sol et sur FM2), retiré quand Tv6 est collée et vissée et que PT est posée et vissée ; pas de fixation au sol (poids, trous, V13). En service, CL2 est tenue par M7, E3/E4 sur Ta1/Ta3, PT/Tv6 et la colle sur FM2 (contacts du modèle ; fixations à confirmer au tableau 3.4). Modèle : rôle de CL2 ; phase 4 du chap. 6.

**D09 — Convention de comptage.** « 85 boîtes, PL1/PL2 et AP2 comprises (83 sans PL1/PL2) » est PROPOSÉ : à valider. Enjeu : lisibilité du dossier et contrôles de `check.py`.

**D10 — Platines.** Contexte : PL1/PL2 droites dans le canal, vis basses dans TQ1. Problème : V6 demande encore confirmation de la vis basse (4×25, déjà dans le modèle) ; dépassement au-dessus de M8 signalé, non bloquant. Enjeu : attache haute de l'escalier. Conséquence : clore V6, garder ou rouvrir le coffrage (V5).

**D11 — Tm6.** Contexte : seul V1 est derrière Tm6. Problème : 2 vis 5×80 (F14, F15) proposées, non validées. Enjeu : pivotement de Tm6. Conséquence : positions à tracer avant de fermer le mur.

**D12 — Niches N1/N2.** Contexte : planchers E7/E8 en P9 posés sur L1/L2. Problème : tenue sur la portée libre non vérifiée. Options : garder P9 · passer en P12 · ajouter une lisse L6 sous la CI. Enjeu : flèche sous charge. Conséquence : calepinage.

**D13 — Linteau J6.** Contexte : fenêtre de N5, linteau validé « si c'est assez solide ». Problème : marge faible sans le collage sous M6. Options : garder 15 · passer à 25 (fenêtre réduite). Enjeu : rive est de M6. Conséquence : découpe de J6, non rattrapable.

**D14 — Porte PP.** Contexte : 3 paumelles de surface sur FM3, porte au ras. Problème : le jeu dépend du modèle de paumelle. À fournir : référence ou cotes de tes paumelles. Conséquence : largeur de découpe de PP.

**D15 — Évier, Fen-C, réseaux (FAIT 17/12 ; restent les cotes de l'évier et le robinet).** Acquis 17/12 (D02) : Fen-C ouvrante en bascule du haut vers le bas, charnières sur le cadre bas, Z 1222→1736 (322 au-dessus du plan) ; sens de basculement : vers l'intérieur (relevé 19/12) ; reste le robinet. Contexte : meuble cuisine non conçu ; cavité sans montant entre MC1 et MC2. Problème : évier (cotes, bacs, position), fenêtre (ouvrant, robinet), eau, évacuation, 230 V, cloison SDB inconnus. Enjeu : fixe tout le meuble. Conséquence : découpe du plan et position des appuis. Notice du frigo : prise de courant accessible en permanence (pas derrière le frigo) ; socle du frigo dégagé (> 200 cm²).
**Décisions de Henri 17/12 (VALIDÉES).** KC1 : évier déjà acheté, bac simple + égouttoir ; bac de 450 collé à la cloison SDB (Y −920), égouttoir côté frigo (à gauche vu depuis la cuisine = Y croissant). KC2 : un bras limite l'ouvrant de Fen-C à 50° ; ni tablette, ni store, ni rideau ; robinet col de cygne, à vérifier avant achat. KC7 : eau (arrivée) et évacuation par le bas de la cloison SDB, chauffe-eau dans la SDB ; **plomberie et électricité hors périmètre du dossier (Henri s'en charge)** ; solives non localisées (V13 reste ouverte) ; cloison SDB = double paroi de 50 en CP 5 avec renforts intérieurs réguliers (non repérés).
**Contrôle robinet (calcul, hypothèses : 50° mesurés depuis la fenêtre fermée ; charnière sur le cadre bas à Z 1222, X ≈ 0 ; ouvrant aussi haut que l'ouverture, 514).** Le dessous de l'ouvrant ouvert est à h = 322 + 0,84·x au-dessus du plan (x = distance au mur, valable jusqu'à x = 394). Tout point du robinet doit rester sous **h ≤ 302 + 0,84·x** (jeu 20) : x = 65 → 357 ; x = 150 → 428 ; x = 250 → 512. Fenêtre fermée : aucun conflit (ouvrant dans le plan du mur). À relever avant achat : hauteur, déport, distance base-sommet et diamètre de perçage.
**Contraintes déduites du modèle.** L7 occupe X 0-45 sous tout le plan : trou du robinet à X ≥ ≈ 65 (ø 35). Tv4 occupe X 573-600 : découpe d'évier dans X 45-573 au plus. Bac 450 + égouttoir > 570 (zone libre Y −920 → −350) : l'égouttoir passe forcément au-dessus du frigo, profondeur sous le plan ≤ 64 moins jeu (V18). Longueur totale ≤ ≈ 980 (Y −920 → 63) pour ne pas toucher J8/J9. Dégagement avec AP1 (Y −350) à vérifier en D18/D19.
**Conséquences.** D16 : meuble autoportant confirmé (cloison à renforts non repérés, aucun ancrage) ; garder libre, côté cloison et en bas, le passage des arrivées et de la bonde. D17 : le bac touche la cloison SDB : la crédence (KC6) doit aussi protéger cette face. D19 : cotes d'évier et robinet nécessaires.
**Relevé de l'évier (Henri, 19/12) :** 757 × 450 hors tout ; pose sur le plan, découpe à 12 mm à l'intérieur du contour (733 × 426) ; égouttoir 320 à gauche (côté frigo), bac 437 à droite (côté cloison SDB) ; le frigo ne dépasse pas côté évier. **Déduit (à valider) :** évier Y −920 → −163 (bac −920 → −483, égouttoir −483 → −163) ; découpe Y −908 → −175 ; bac hors de l'emprise du frigo (Y −345 → 250, marge 138) ; égouttoir au-dessus du frigo sur 170 (Y −345 → −175), profondeur sous le plan ≤ 64 moins jeu (V18) ; frigo inchangé, AP1 à Y −350 ; fin d'évier à 226 de J8/J9. **Restent à relever :** profondeur du bac et de l'égouttoir sous le plan, position en X de la découpe (426 de large dans X 45–573 au plus), référence du robinet.

**D16 — Structure et façade (FAIT 18/12 : KC3 = A, KC4 = portes).** Options étudiées : structure A cadre sapin et chutes (≈ 2-3 kg) · B caisson CP (≈ 10-12 kg, bas à découper pour la bonde) · C pieds seuls ; façade portes · tiroirs (bloqués par le siphon) · ouvert. **Décisions d'Henri 18/12 (VALIDÉES) :** KC3 = **A, cadre sapin et chutes**, meuble autoportant ; KC4 = **deux portes** ; évier de **2 kg** ; **sorties d'eau et de bonde dans la cloison SDB à X ≈ 50, Z ≈ 400** (plomberie hors dossier, D15) ; **aucune charnière en stock** (choix au débit, D22). **PROPOSÉS, à géométriser en D19 :** AP1 = pied avant côté frigo (sapin 27×45, symétrique d'AP2, Z 0 → dessous de Tv4) ; AP3 (nom provisoire) = pied avant côté cloison SDB, porte le bout de Tv4 ; un pied arrière sous L7 (milieu de sa portée, posé contre le pare-vapeur, aucune vis dans la membrane) ; traverses hautes à dessiner ; ni traverse basse ni fond côté cloison (passage de la bonde, D15). Vantaux ≈ 255-285 de large selon la pose (entre pieds ou en applique). **Indicatif :** L7 seule fléchit d'environ 2 mm par 20 kg au milieu (E 10 000, appuis simples, portée ≈ 715 ; hypothèses). **Conséquences :** D18 se réduit à valider AP1 et ses liaisons ; D19 ajoute ≈ 4 à 6 boîtes (check.py attend 85 : convention D09 à adapter) ; D20 (V21 : pied arrière sous L7) ; D22 (tasseaux 27×45, CP des vantaux, charnières) ; V26 mise à jour.

**D17 — Crédence.** Matériau, hauteur, étanchéité au mur et sous Fen-C. Conséquence : débit, silicone.

**D18 — AP1.** Contexte : appui côté évier, non géométrisé. Problème : position et jeu latéral contre le frigo. Enjeu : extrémité de Tv4 et portée libre au-dessus du frigo. Conséquence : AP1 entre dans `model.py`. Mise à jour 16/12 : niche de 600 de la notice du frigo → AP1 à Y −350 (frigo de 595 contre CL2, 5 de jeu côté évier).

**D19 — Géométriser le meuble, AP1 et Tv5.** Contexte : J8/J9 et E3-E5 posent sur le plan au-dessus du frigo (≈ 150 kg avec une personne sur M7/M8, effet dynamique). Travail : à partir de KC1-KC7, ajouter meuble cuisine, AP1 et Tv5 dans `model.py`, calculer la descente de charges, vérifier la flèche de Tv4 ; `check.py` à 0 collision (comptes de boîtes à mettre à jour). Enjeu : sécurité de la volée 2. Conséquence : peut rouvrir D07, D18.

**D20 — L7.** Contexte : lisse arrière, ancrée dans MC1 et MC2 seulement, avant frigo et plan. Problème : entraxes et position des vis ; MC2 : 5 visibles seulement hors cloison SDB (relevé 17/12) ; pare-vapeur percé (patchs). Enjeu : seul ancrage mural du plan. Conséquence : non démontable une fois le frigo en place.

**D21 — Mise en page.** Contexte : demandes graphiques d'Henri dans `noyau/MAQUETTE.md`. Méthode : un chat par lot (A charte, B repère et lecture, C cotes et vis, D contenu) ; les lots n'attendent pas D01-D20. Relecture finale une fois la géométrie figée : chapitre par chapitre (1.4 à 1.7, perspectives, coupes, couverture, 2.2 avec la photo du nez à joindre par Henri), planches de 4 pages. Lot C (15/12) : cotes par élément et report des positions sur les axes (1.4-1.7, 2.1, 2.2, 3.1 en 3 pages, 3.2, 3.3, 4.1-4.3, 4.6), vis par type (3.1, 3.2) ; hypothèse à confirmer : vis 4×40 de M5 à X 13,5mm (axe de FM1) ; reste à positionner : 4×30 et 4×25 (platines), L7 (V21), Tv2-Tv1. Enjeu : lisibilité au montage.

**D22 — Débit réel.** Contexte : calepinage par rangées, chutes élevées, épaisseurs des tiroirs en hypothèse. À fournir : formats de panneaux possédés ou à acheter, épaisseurs réelles des pièces de tiroirs. Travail : recalculer calepinage et chutes, remplacer les hypothèses. Enjeu : achat et découpe. Conséquence : panneaux achetés en trop ou pièces qui ne sortent pas. Mise à jour 16/12 : panneau du plan = LM réf. 65508716 (2500 × 1220 × 18) ; le reste est réservé à deux autres plans hors escalier (500 × 760 et 450 × 1000) ; recalculer le calepinage du chap. 5 en conséquence.

**D23 — Relecture croisée.** Contexte : comme pour la v13. Travail : ton collègue relit le rendu de test avec la consigne de lister les incohérences ; tu colles sa liste ; on traite point par point avant de corriger. Enjeu : erreurs avant découpe.

**D24 — Jalon v15.** Déclencheur : « version suivante ». Le chat propose le numéro, incrémente `VERSION`, commit « v15 : … » (poussé après ton accord), puis tu crées l'étiquette sur GitHub (Releases > Draft a new release).

**D25 — PDF final.** Seulement sur « feu vert », quand les étapes précédentes sont closes : « Escalier Tiny - étude complète v15.pdf », généré et envoyé.

**D26 — Garde-corps.** Bord sud de M5 ouvert côté salon. Risque de chute ; reporté, à dessiner avant usage de l'escalier.

**D28 — Fiches pas à pas.** Contexte : le chap. 6 (7 phases) commence au repérage ; découpe et assemblage des caissons en atelier absents, phase 4 surchargée. Travail : une fiche par étape (pièces par ID, vis type et nombre, zoom coté tiré du modèle, contrôle avant de continuer, rappel des vigilances). Question à trancher : une astérisque *Vn par document au lieu d'une seule pour l'ensemble. Enjeu : montage sans jongler entre documents.

**D29 — Erreurs et incohérences à corriger (EN COURS, repérées le 17/12 ; 14 points sur 14 corrigés, 29.10 et 29.11 par le relevé D02).** Contexte : relecture croisée de `model.py`, des vigilances, de cette liste et du noyau. Chaque point est à confirmer puis corriger, partout où il apparaît.
- ●●● **29.1 Section de AP2 (CORRIGÉ 17/12 : 27×45, X 555–600).** `PIECES['AP2']` : matériau « Sapin 27×45 », boîte 27×27 (X 573–600, Y 263–290). NOYAU §2 et V17 disent 27×45 ; fiche D07 dit 27×45 et X 555–600. Choisir la section, aligner boîte, textes et débit (la section du débit est déduite de la boîte). Le flambement « ≈ 1 t » correspond à 27×45 ; en 27×27 : ≈ 0,6 t (Euler, E 10 000, L 837, articulé).
- ●●● **29.2 Flèche de Tv4 (CORRIGÉ 17/12).** D07 et V17 : « divisée par ≈ 4,6, ≈ 1,5 mm sur chant ». Une 27×45 retournée de plat à chant gagne (45/27)² ≈ 2,8 ; 4,6 = (45/27)³, valable seulement à largeur constante. Ordre de grandeur (100 kg au milieu, L 650, E 10 000, appuis simples) : ≈ 7,6 mm à plat, **≈ 2,7 mm sur chant**. Recalculer, corriger D07 et V17.
- ●● **29.3 Section de Ta1 et Ta3 (CORRIGÉ 17/12 : 15×18, déjà tranché en A19).** Matériau « Sapin 18×18 », boîtes 15×18 (Y 235–250). `notes.json` A19 dit déjà 15×18.
- ●● **29.4 V25, repli C (CORRIGÉ 17/12 : L2 en un seul tronçon X 836–1238, vis X 900, 1100, 1225).** Le tronçon « X 450–452 » de L2 ferait 2 mm de long ; des vis de sol de L2 (X 500, 700) tombent dans la partie supprimée. Repli à redéfinir avant D03.
- ●● **29.5 V25, repli B (CORRIGÉ 17/12 : façade raccourcie par le bas, caisse remontée).** « Remonter T1 de 5 (façade Z 35–245) » : le haut ne bouge pas, c'est une façade raccourcie de 5. Reformuler ou recoter avant D03.
- ●● **29.6 Réserve des vis hautes dans S1 (CORRIGÉ 17/12 : ≈ 8 mm).** D01 et V8 : « réserve de 5 » (35 − 30) sans déduire la platine de 3, alors que V6 la déduit. Réserve ≈ 8 ; à recalculer.
- ● **29.7 (CORRIGÉ 17/12, rôles déduits de la géométrie) Rôle de Ta1 à Ta13** (16 taquets, a/b compris) : tous « Ta14 : about de Tv4 (v14) » (rechercher-remplacer qui a débordé). Imprimé dans les tableaux du PDF.
- ● **29.8 (CORRIGÉ 17/12) Rôle de J3 et J5** : « Joue (J6 : fenêtre Y 390–535,5 × Z 1117–1314) », description de J6 recopiée.
- ● **29.9 (CORRIGÉ 17/12) Rôle de E1, E2, E6** : « E3-E5 coupées au nez (Π+3) », description de E3-E5 recopiée.
- ●● **29.10 Raccords sur MC1 (CORRIGÉ 17/12 par le relevé D02).** TR3 et R1 commencent à Y −165, TR6 à TR8 finissent à Y −165 : c'est l'axe de MC1 (−182 → −148), pas sa face. R1 est dite « entre MC1 et V1 ».
- ● **29.11 Largeur de MC1 (CORRIGÉ 17/12 par le relevé D02).** Section « 35 en Y », bornes −182 → −148 = 34.
- ● **29.12 (CORRIGÉ 17/12) Renvois périmés dans les vigilances** (imprimées au chap. 7) : « §5 » (V16, V25), « §6 » (V24), « §7 » (V13, V24), « §9.2 » (V21, V26), « §4.6 » (V22) viennent de l'ancienne numérotation.
- ● **29.13 (CORRIGÉ 17/12) Titre de D09** : « 84 boîtes » alors que le modèle et la fiche disent 85.
- ● **29.14 (CORRIGÉ 17/12) NOYAU périmé** : §3 « prochaine action : D01 » (faite) et « liste D01–D26 » (elle va jusqu'à D29) ; §1 « ≈ 40 pages » contre 51 au §3.

## Contrôles au montage (sans décision à prendre)
V4 rigidité de la volée 1 avant collage · V12 gêne éventuelle de TQ1 sur E5 · V20 avant-trous, jamais de vis dans le chant.
