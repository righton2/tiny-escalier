# Maquette PDF — demandes graphiques d'Henri (14/12/2026)
*Un chat par lot : « Applique le noyau (righton2/tiny-escalier) : D21 lot A ». En cas d'écart avec les règles de dessin du noyau (§1), ce fichier prime. Tester seulement les chapitres témoins (`gen/build.py --only …`), document entier après le dernier lot.*

## Lot A — Charte (tout le document) · FAIT SUR TOUT LE DOCUMENT (sans rendu ; rendu de contrôle à valider par Henri)
- Tableaux : filet horizontal sous chaque ligne ; remplir la page (saut seulement au changement de groupe).
- Textes : titres et sous-titres hiérarchisés (plus grands ou capitales), retours à la ligne, éléments clés en gras, compact et cohérent.
- Unités : « mm » collé après chaque mesure (2030mm).
- Sous-titre de page : dans le bandeau noir, en bas à droite, bandeau non agrandi.
- Encadrés : CONSEIL / INFO / NE PAS OUBLIER / ATTENTION selon la nature.

## Lot B — Plans : repère et lecture · FAIT SUR TOUS LES PLANS (sans rendu ; rendu de contrôle à valider par Henri)
- Repère d'axes en bas à droite, dans la marge (ou espace libre), jamais sur le tracé. Chaque repère au plus près de son schéma : sur son côté, vers le bas, ou juste dessous ; à droite (vue de gauche : à gauche). Perspectives comprises.
- Quadrillage clair mais bien visible sur les graduations (tirets gris, par-dessus les aplats).
- Légende encadrée par plan : **ID** : nom, réf. au tableau des éléments, pages ; ID en gras.
- Tout élément mis en valeur : étiquette et légende (ex. tasseaux du 2.1).
- Étiquettes hors des lignes (aplat ou marge), flèches agrandies si besoin.

## Lot C — Plans : cotes et vis · FAIT SUR TOUS LES PLANS (rendu de contrôle à valider par Henri) · reste : 4×30 et 4×25 (platines), 4 vis de L7, vis Tv2-Tv1 (positions absentes du modèle)
- Cotes X, Y, Z de chaque élément utile à la construction, sur tous les axes (1.7, zooms 3.1) ; si trop chargé, garder les plus utiles.
- (15/12) Sur **tous les plans** : flèches de cote donnant la taille de chaque élément quand c'est nécessaire (en X comme en Y ou Z) et report des positions des éléments sur les axes.
- Vis : cercle avec croix, **une couleur par type** (7 types : 5×80, 5×70, 4×60, 4×50, 4×40, 4×30, 4×25 ; exception à la règle couleur du noyau), types en légende, positions cotées (3.2).

## Lot D — Contenu · témoins 0l, 1.1, 2.2, 3.3 · FAIT SUR TOUT LE DOCUMENT (rendu de contrôle à valider par Henri ; ensembles du 4.5 et densités du poids : `gen/ens.py`)
- Supprimer les notes internes (ex. « Les identifiants ne sont jamais encadrés »).
- Titres compréhensibles ; « Coupe A, B, C, D, E » au lieu de « A-A, E-E ».
- Remplacer « Π » par « nez oblique » (ex. « nez oblique + 3mm »).
- Lecture du dossier : « Un repère *Vn signale un point à vérifier, détaillé au chapitre 7. »
- Tableau des éléments (4.5) : groupé **par ensemble** (marches, penderie, niches, tiroirs, C7-C8, renforts et fixations, plan de travail), pas par caisson.
- Annexes A (notes de modification) et B (contrôles) : **retirées du PDF** (sommaire et renvois à jour).
- Coupe E : **conservée**, avec étiquettes, pour situer montants et fenêtres en plan.
- 1.1 : ajouter la hauteur, les chiffres utiles et le poids estimé (densités supposées, signalées).
