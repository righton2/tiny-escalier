# tiny-escalier — pack de travail « Escalier Tiny » (plan A850)

Objectif : réduire la consommation de jetons (≈ 50 000 → ≈ 8 000 noyau + ≈ 5 000 modèle). Version courante : `VERSION` dans `model/model.py` ; jalons = étiquettes Git `vN`. Le PDF est numéroté `vN.M` : M = nombre de commits, automatique (+1 à chaque push ; « + » = modifications non commitées).

| Dossier | Contenu | Chargé à chaque chat ? |
|---|---|---|
| `noyau/NOYAU.md` | règles, conventions, décisions, état, pièges, table V1–V26 (à coller dans le projet claude.ai) | oui |
| `model/model.py` | **source unique des cotes** : 85 boîtes, ossature, fenêtres, fixations, mezzanine | oui (joint/cloné) |
| `model/vigilances.json` | V1–V26 texte complet | à la demande |
| `tools/check.py` | contrôles : 85 boîtes / 83 sans PL, 0 collision, contacts, vis, V1–V26, taille du noyau | avant toute génération |
| `tools/noyau_vig.py` | régénère la table des vigilances du noyau | rarement |
| `gen/lib.py`, `gen/build.py` | générateur PDF par chapitre (`--status`, `--only`), contrôle de chevauchement | pour générer |
| archives (hors dépôt, PC d'Henri) | dossier intégral v14, historique, anciens dossiers | non |

## Démarrer un chat
```
Applique le noyau (righton2/tiny-escalier) : D01
```
Cloner ce dépôt, `git pull`, lire `noyau/NOYAU.md` et suivre sa procédure. `D01` = fiche de `noyau/DECISIONS.md`. Aucun push sans l'accord d'Henri.

## Utilisation
```
python3 tools/check.py                         # doit afficher « Tous les contrôles passent »
python3 gen/build.py --status                  # documents A-D et chapitres
python3 gen/build.py -d sortie                 # les 4 PDF (A Plans, B Débit, C Pose, D Suivi)
python3 gen/build.py --only 1.4,1.5 -o t.pdf   # test d'un chapitre
```
Modifier le modèle par **remplacement ciblé** dans `model/model.py`, jamais par réécriture. Les scripts ne persistent pas d'un chat à l'autre : cloner ce dépôt (ou le joindre) au début de chaque chat.

## Limites connues (v14)
Générateur complet (tous les chapitres, 51 pages, 0 chevauchement, une astérisque par vigilance) mais mise en page de base : vues petites, cotes partielles, perspectives axonométriques, photo du nez absente, pièces de tiroirs (épaisseurs) en hypothèse, calepinage par rangées sans optimisation. AP1, Tv5 et le meuble cuisine ne sont pas géométrisés (KC1–KC7 en attente). Aucun PDF final n'est produit sans feu vert d'Henri.
