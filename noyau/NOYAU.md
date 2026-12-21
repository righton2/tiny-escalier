# NOYAU — Escalier Tiny (plan A850) — état v14 (13/12/2026)
*Lu au début de chaque chat (dépôt GitHub righton2/tiny-escalier). ≈ 8 000 jetons. Les COTES ne sont PAS ici : elles sont dans `model/model.py` (seule référence ; une décision n'existe que si elle est dans ce fichier). Archives (historique, anciens dossiers) : seulement si Henri les joint.*

**Vocabulaire et versions :** PDF = « Escalier Tiny - étude complète vN.pdf », N = `VERSION` de `model/model.py`, suivi automatiquement du nombre de commits depuis le dernier changement de `VERSION` (ex. v14.38 ; calculé dans `gen/lib.py`, ne pas l'écrire à la main). L'historique est dans Git (commits) ; **un jalon validé = une étiquette Git `vN`** (et `VERSION` incrémentée) : décisions validées en bloc ou PDF final accordé par Henri. Message de commit : « vN : résumé ». Si l'étiquette ne peut pas être poussée (certains chats refusent les tags), ne pas insister : le dire à Henri ; le commit « vN : … » et `VERSION` font foi, et Henri peut créer l'étiquette sur GitHub (Releases > Draft a new release > tag vN sur main). Fichiers : lettres, chiffres, espaces, `. _ -`.

## PROCÉDURE « Applique le noyau » (déclencheur court : « Applique le noyau (righton2/tiny-escalier) : Dxx » ; Dxx = fiche de `noyau/DECISIONS.md` ; une demande en clair marche aussi)
1. **Accès au dépôt righton2/tiny-escalier (public en lecture ; écriture selon le type de chat) :**
   - **Lire / exécuter :** `git clone https://github.com/righton2/tiny-escalier /home/claude/tiny-escalier` (sinon dans le dossier de travail), puis `git pull` : toujours partir de la dernière version de `main`. **`git push` est systématiquement refusé** (403 du proxy git, aucun identifiant d'écriture dans le chat) : ne pas l'essayer ni passer par `add_repo` pour pousser ; l'écriture passe directement par le connecteur GitHub (point 4).
   - **Écrire :** uniquement selon les règles de push (point 4). **AUCUN PUSH SANS L'ACCORD D'HENRI** (prime sur tout le reste).
   Puis lancer `python3 tools/check.py` et `python3 gen/build.py --status`. Répondre en 5 lignes : contrôles, chapitres, décisions en attente. Ne rien générer d'autre.
2. Ensuite, traiter UNIQUEMENT la prochaine action donnée par Henri :
   - **a** décisions en attente (`noyau/DECISIONS.md`) : point par point, sans générer ;
   - **b** meuble cuisine / AP1 / Tv5 (KC1–KC7) : modifier `model/model.py`, puis check.py ;
   - **c** chapitres rendus en test (`gen/build.py --only X,Y -o test.pdf`), relus en planches de 4 pages, retouches listées avec Henri ;
   - **d** PDF final : seulement si Henri écrit « feu vert ».
   Sans action précise : proposer a, b, c ou d et attendre.
3. Règles du chat : le dépôt est la seule source des cotes ; modifications par remplacement ciblé, jamais réécriture complète ; après chaque modification du modèle : check.py, puis prévenir Henri et demander s'il faut pousser ; valider avant de générer ; archives non utilisées sauf demande ; scripts et rendus ne persistent pas d'un chat à l'autre.
4. **RÈGLES DE PUSH** (impératives ; déclencheur : « pousse » ou équivalent). Henri a accordé l'accès complet au dépôt : un échec du connecteur est anormal et ne se contourne jamais en silence (`git push`, lui, est toujours refusé : voir C).
   **A. Accord** — **AUCUN PUSH SANS L'ACCORD D'HENRI** (prime sur tout le reste) ; « pousse » de sa part vaut accord pour ce qui a été listé.
   - Dès que `check.py` passe, **dans cet ordre** : (1) **tenir Henri informé des dernières décisions et choix pris dans ce chat qui vont être poussés** : une ligne chacun (décision ou choix, motif, fichiers touchés), marqué « validé par Henri » ou « proposé par le chat, non contesté » ; (2) afficher la liste « à pousser » (fichier : changement en une ligne) et la liste « non validé / douteux » ; (3) seulement ensuite poser la question avec l'outil de choix (AskUserQuestion ou équivalent), 2 boutons **VALIDER** / **ANNULER**. Sans outil de boutons : demander de répondre VALIDER ou ANNULER.
   - **VALIDER** : pousser les fichiers listés, vérifier le commit sur `main`, confirmer.
   - **ANNULER** : ne rien pousser ; résumer les actions non poussées (une ligne numérotée chacune), puis pour CHACUNE demander « mettre en attente ? » avec 2 boutons **OUI** / **NON** (4 questions au plus par appel, enchaîner).
     - **OUI** : l'ajouter à `noyau/DECISIONS.md` (nouveau Dxx, état EN ATTENTE, fiche assez précise pour refaire le changement). OUI vaut accord pour pousser cette seule mise à jour de la liste.
     - **NON** : point abandonné ; annuler la modification locale, ne plus le proposer.
   - Toute autre réponse (texte libre, pas de réponse) = pas d'accord : ne rien pousser.
   **B. Périmètre** — ce qui est poussé
   - **Ne pousser QUE ce qu'Henri et le chat ont validé ensemble.** Avant tout push, présenter la liste « à pousser » (fichier : changement en une ligne) et la liste « non validé / douteux ».
   - **Doute ou oubli** (point modifié mais jamais validé, point dont Henri n'a pas parlé, changement non écrit dans model.py, fichier touché par accident) : ne pas le pousser, le signaler à Henri et lui proposer explicitement « oui, mettre à jour » ou « non, laisser en l'état », puis attendre sa réponse.
   - **Pousser un lot = l'appliquer à TOUT le document.** Les PDF de contrôle (chapitres témoins) servent à la mise au point. Au « pousse » / VALIDER : étendre les modifications validées à tous les chapitres concernés, contrôler le document complet (`check.py`, 0 chevauchement), pousser, **sans générer ni livrer de nouveau PDF de contrôle**. Le PDF final reste soumis au « feu vert ».
   - **Même règle pour toute décision ou relevé validé (Dxx, mesure d'Henri).** Au « pousse », la modification doit être effective sur **toutes les pages où l'élément apparaît** (vues et coupes, tableaux, calepinage, ordre de pose, vigilances, fiche 1.1), pas seulement sur les vues de contrôle. Avant de dire « effectif partout » : (1) chercher dans le PDF complet (`pdftotext`) les **anciennes valeurs** et les identifiants concernés, lister les pages ; (2) distinguer **appliqué au modèle et aux pages** de **seulement noté** (ex. acquis d'un relevé, texte de vigilance) et le dire à Henri ; (3) `git pull` juste avant le push et vérifier qu'un autre chat n'a pas écrasé du travail déjà poussé (comparer les fichiers touchés avec la version précédente).
   **C. Exécution**
   - Étapes : (a) `git status` + diff ; (b) `python3 tools/check.py` — en cas d'échec, ne rien pousser, expliquer et proposer une solution ; (c) si décision validée ou modèle modifié, mettre à jour NOYAU.md (§3 état) et `noyau/DECISIONS.md` et `python3 tools/noyau_vig.py` ; (d) `git pull`, un seul commit clair, push sur `main` par le connecteur ; (e) vérifier le commit sur main ; (f) répondre en 3 lignes : fichiers poussés, contrôles, message du commit.
   - **Voie d'écriture unique : le connecteur GitHub, directement** (`git push` est systématiquement refusé faute d'identifiants : ne pas l'essayer). `push_files` sur righton2/tiny-escalier, branche `main`, **un seul commit** regroupant uniquement les fichiers modifiés, contenu lu depuis le clone (outils `mcp__github__*` à charger par ToolSearch si besoin). Si le connecteur échoue, passer à D. Aucun identifiant ne se demande à Henri.
   - **Un seul chat pousse à la fois :** `git pull` juste avant de modifier ; pousser seulement quand `check.py` passe ET qu'Henri a donné son accord.
   - **Après tout push :** vérifier que le commit est bien sur `main` (`git ls-remote` ou `get_commit`), et le dire à Henri avec le message du commit. Ne pas conclure « terminé » tant que le commit n'est pas sur `main` ou que la livraison n'est pas faite.
   **D. Si un push échoue ou n'est que partiel** (connecteur), dans cet ordre, sans sauter d'étape :
     1. **Rapport** : erreur exacte, « mis à jour sur GitHub » (fichiers + commit) et « NON mis à jour » (fichiers + raison), plus la **cause probable** (droit d'écriture de l'application GitHub de Claude sur le dépôt, protection de `main`, commit de base périmé, connecteur déconnecté).
     2. **Proposer SYSTÉMATIQUEMENT à Henri de connecter le connecteur GitHub** pour terminer le travail, à chaque échec : carte de connexion si l'outil existe, sinon Paramètres > Connecteurs > GitHub. Déjà connecté mais refusé : proposer de le reconnecter et de vérifier le droit d'écriture sur le dépôt. Puis attendre ; une fois connecté, `git pull`, pousser le reste (l'accord déjà donné vaut pour la même liste), vérifier le commit.
     3. **Dernier recours** (connexion refusée ou nouvel échec), livrer en fichiers téléchargeables (présentés avec `present_files`) : un **zip** des seuls fichiers non poussés (arborescence du dépôt conservée), un **patch** `git format-patch origin/main`, et le **lien d'envoi cliquable** [Envoyer sur GitHub](https://github.com/righton2/tiny-escalier/upload/main) avec le message de commit à coller.
        Préciser à Henri : GitHub ne décompresse pas un zip (le décompresser, puis glisser les fichiers et dossiers sur la page) ; l'envoi web écrase sans détecter les conflits (donner le commit de départ, à comparer au dernier de `main`) et ne supprime aucun fichier (suppressions listées à part) ; le patch ne passe pas par cette page (`git am` ou autre chat).
   **E. Tout problème** (hors échec de push)
   - **Tout problème détecté** (incohérence, accès refusé, versioning, conflit de fusion, push partiel, contrôle en échec, autre) : l'expliquer en clair avec le message d'erreur exact et **proposer une solution** ; ne pas contourner en silence, ne jamais écraser (`--force`) sans l'accord d'Henri.

5. **Pour chaque action ou décision à prendre** (liste : `noyau/DECISIONS.md`) :
   - Les traiter dans l'ordre logique de classement, c'est-à-dire l'ordre où elles se débloquent.
   - Chaque action se traite dans un chat séparé (autant que possible ; le rappeler à Henri si besoin).
   - Synthétiser explicitement le contexte, la problématique, l'importance de la décision, ses conséquences et toute autre information pertinente. Ajouter le numéro de page du PDF qui permet de bien visualiser le contexte de la décision.
   - Quand la demande est traitée, vérifier si elle a été poussée. Sinon, demander à Henri s'il faut la pousser.
   - Quand la demande semble traitée définitivement, donner à Henri le message du nouveau chat (« Applique le noyau (…) Prochaine action : … ») avec la prochaine action logique à traiter.

## 0. Règles de travail (par priorité)
1. **Henri** : France (Orléans), bricoleur, construit seul sa tiny house sur remorque. **Français, précis, technique, sans bavardage. Économiser les ressources** (pas d'outil inutile, pas de redite). **Poids minimal** à chaque décision.
2. **Valider AVANT de générer.** Rien de PDF sans feu vert (§3). Ne pas modifier un PDF sans demande.
3. « Réponds juste à ce point » = traiter ce seul point, sans élargir, sans fichier, attendre.
4. « Des solutions » = options + recommandation motivée, puis attendre son choix.
5. **Revue :** liste des points (corrigé / solution proposée) → validation point par point → génération.
6. **Cohérence avec le modèle.** Erreur ou oubli : le dire simplement, corriger, consigner. Les mesures relevées d'ossature sont fixes : ne pas les modifier sans demande. **Schéma d'ossature du 11/12/2026, recalé au relevé du 17/12, corrigé les 19 et 20/12 = référence unique** (`OSSATURE`, `FENETRES`).
7. Un complément daté d'Henri « annule et remplace » le dossier, sauf fait géométrique du modèle contredit ou collision de noms (le signaler).
8. Statuts : **VALIDÉ** (dit/accepté par Henri) · **PROPOSÉ** (non contesté) · **OUVERT** (décision ou donnée manquante). Signaler « à vérifier » plutôt que bloquer, sauf collision réelle.
9. **Un chiffre, une source** : jamais de cote recopiée dans un texte ; renvoyer à l'ID de pièce. Changements au dossier = **remplacements** (old → new), jamais réécriture complète.
10. Pas de prix ni de liens commerciaux non vérifiés ; avant de recommander un produit/outil, vérifier ce qu'Henri possède. Schémas ASCII bienvenus pour le spatial.
11. Avant toute génération : `python3 tools/check.py` (85 boîtes, 0 collision, vis, vigilances) doit passer.

## 1. Repère et conventions (partout)
- **X** profondeur depuis le mur gauche (ouest) vers l'est. **Y** le long du mur, **Y = 0 au nez de mezzanine AU MUR**, croît vers le salon (sud) ; mezzanine/évier Y < 0 ; paroi SDB Y = −920. **Z** au-dessus du plancher fini (Z = 0). Boîte = (x0,x1,y0,y1,z0,z1) en mm.
- Nez oblique Π : **Y = 0,1348·X** (7,68°) ; platines/TQ1/M8/E3-E5 coupés à Π+3 (canal des platines).
- Vues : **SUD** (depuis le salon) horiz = X ; **EST** (depuis l'entrée) horiz = −Y (salon à gauche, mezzanine à droite) ; **NORD** (depuis la cuisine) horiz = −X (mur à droite) ; **DESSUS** horiz = X, vert = −Y (mezzanine en haut). SUD/NORD/DESSUS voient le mur par la tranche : **fenêtres visibles seulement en EST, perspectives, coupe D-D, coupe horizontale E-E (Z 1500)**.
- Règles de dessin (PDF) : (1) **aucun chevauchement de texte** (contrôle auto) ; (2) point de vue dans chaque titre de vue ; (3) axes X/Y/Z avec flèches et graduations partout ; (4) **mezzanine sur chaque vue** ; (5) gris distincts + hachures, **couleur seulement** ossature (orange `#f28c28` transparent), fenêtres (bleu `#9ed9ea`), encadrés ; (6) découpes/débits **uniquement chapitre 5** ; (7) noms : marche M1…M8 = caisson C1…C8, joues J, niches N, tiroirs T1–T3, penderie P, étagères E, cloisons CL/CM ; **S1 = solive du nez** ; **KC1–KC7** = questions meuble cuisine ; D3 = colle ; **J6 = joue unique en gradins C6-C8** (ex J6+J7+J8+J9, 20/12 ; « J7 », « J8 », « J9 » = ses zones basse, haute et intermédiaire, boîtes de contrôle) ; J5 = joue simple ; PTa = avancée du plan (pièce en L avec PT) ; (8) **vigilances : une seule astérisque *Vn dans tout le PDF**, tableau au chap. 7 avec page de l'astérisque (génération en deux passes) ; (9) étiquettes : identifiants jamais encadrés ; texte au bout d'une flèche fine sur fond `#fbf8ec` ; perspectives : flèches courtes + ID ; (10) encadrés (astuce, à ne pas oublier, attention, danger, à voir plus tard, à valider) réservés aux éléments à valoriser ; (11) tableaux : en-tête sombre, lignes alternées `#efefec` ; (12) bas de page 0,10 réservé aux encadrés : dessins s'arrêtent à 0,13 ; (13) ossature en orange transparent sur plans de fixation/renforts/coupes.
- Gabarit A4 paysage 11,69×8,27 : bandeau noir 6,5 % + filet doré ; pied « Escalier Tiny - étude complète - plan A850 - cotes en mm » ; 60 pages. Couverture = style **blueprint noir et blanc** pour imprimante laser (fond blanc, quadrillage gris, cadre à repères de zones, perspective SE avec cotes 1250/850/2030, cartouche) ; aucune page en couleur hors ossature/fenêtres des perspectives et encadrés.
- **Demandes graphiques d'Henri :** `noyau/MAQUETTE.md` (lots A à D, D21) ; prime sur les règles de dessin ci-dessus en cas d'écart.
- **4 documents (17/12, D27)**, un PDF chacun, même numéro : **A** Plans et légendes (1, 2, 4.1-4.4, 4.6) · **B** Débit et achats (4.5, 5) · **C** Fabrication et pose (3, 6 ; fiches pas à pas à écrire, D28) · **D** Suivi (4.7, 7). Pagination propre à chaque document, renvois « B p.4 » ; une astérisque par V sur l'ensemble des 4. Répartition : `gen/reg.py` (VOLS).
- **Chapitrage PDF :** Couverture/sommaire/lecture · 1 L'ouvrage (1.1 fiche, 1.2-1.3 perspectives SE/NE, 1.4-1.7 vues SUD/EST/NORD/DESSUS) · 2 Support (2.1 élévation ossature + coupe E, 2.2 nez oblique) · 3 Fixation (3.1 EST, 3.2 dessus, 3.3 coupes A, B, C, D, 3.4 tableau fixations, 3.5 éléments) · 4 Éléments (4.1 penderie/tiroirs, 4.2 niches, 4.3-4.4 renforts, 4.5 tableau des éléments par ensemble, 4.6 plan de travail, 4.7 meuble cuisine) · 5 Débit/calepinage (panneaux 2500×1220, dont le LM réf. 65508716 pour le plan ; tasseaux barres 2400 ; trait de scie 4 ; shelf-packing ; sections 27×45, 27×30, 27×27, 27×84, 27×70, 18×18) · 6 Mise en œuvre (phases 0-6) · 7 Vigilances V1–V26 (annexes retirées du PDF).

## 2. Décisions de conception (VALIDÉES sauf mention) — cotes → model.py
- **Escalier 850** : 8 marches/caissons, montée 225, dernière contremarche 230 ; volée 1 M1–M4 (Y 300–850), plate-forme M5, volée 2 M6–M8 ; toutes faces sud coplanaires (Y 850) ; marches CP bouleau 21, caissons CP peuplier ; C7-C8 **autoporteurs** (pas de Tm7/Tm8 ; pas de joue nord sur C8). Contrôle de rigidité avant de coller C7-C8 au mur ; renforts options 2/3 en réserve (R1 = ancrage haut possible).
- **Dernière marche** : M8 et E3-E5 coupés à Π+3 ; **platines PL1/PL2 40×3 conservées sans coffrage**, droites, dans le canal ; haut 2 vis 4×30 dans S1 (Z 1955, 1980), bas 2 vis 4×25 dans **TQ1** (Z 1752, 1768) ; **TQ1 27×45** collé D3 sous M8 + 4×60 par le dessous (V12). Platines dépassent ≈ 190 au-dessus de M8 : signalé, non bloquant.
- **Niches N1–N4** traversantes, carrés fermés sur 4 côtés avec cloison intermédiaire CI propre à chaque niche (jamais fusionnées) ; planchers E7/E8 ; J1, J2, J4 supprimées, J3 conservée ; **joue J6 (VALIDÉ 20/12)** : J6, J7, J8, J9 en une seule pièce en gradins (Y 63–562,5 × Z 27–1779 ; pied au sol pour Y ≥ 250, repose sur le plan pour Y < 250 ; fenêtre de N5 dans sa zone J6), J5 reste un rectangle simple ; **Ta14** (18×18 sous M4). **N5** fermée au sud (CM6 pleine), ouverte à l'est par fenêtre dans J6 ; FN5 ; Tm6 raccourci.
- **Penderie P** (X 0–435) : tringle Ø25 Z 1050 ; porte PP + **3 paumelles de surface** sur FM3. **T1 maintenu** (décision 12/12) ; **L2 raccourcie à X 836–1238, 3 vis de sol** (D03, 20/12 : option C ; V25).
- **M5 sur FM1** (« FM1 haute ») : 4×40 + D3 ; Lc1 supprimée ; Lc2 = colle D3 seule (CL2/FM2) ; Lc3 supprimée.
- **Plan de travail (VALIDÉ 12/12)** : CP **Twin Okoumé CTBX 18** (panneau LM réf. 65508716, 2500×1220, densité 510, plan ≈ 6,4 kg ; le reste du panneau : 2 autres plans hors escalier 500×760 et 450×1000), **une couche**, pièce unique en L (PT+PTa), dessus Z 900 = dessus de M4, jusqu'à la SDB (Y −920) ; porte J8/J9 (+E3-E5). Appuis : **L7** (arrière, vissée dans MC1/MC2), **Tv4** (rail avant), **Tv6** (sur CL2, porte le plan X 0–435), **AP1** (côté évier), **AP2** (pied sous Tv4, côté escalier), Tv5 (sous J8/J9). Au-dessus du frigo : L7, Tv5, Tv6 plats (27) ; Tv4 sur chant 27×45 (jeu 19). CL2 au sol (ne pose pas sur le plan). **Plan en porte-à-faux au mur seul : écarté.** Ancrage mural : seulement MC1 et MC2 (entre eux, cavité vide : meuble autoportant). Ordre : **L7 avant frigo et plan ; CL2 avant le plan ; AP2 puis Tv4 après M4**.
- **Ossature montée et isolée** : pas de traverse ajoutée ; vis 5×80 à travers bande de joint (Tescon/butyle) ; **pare-vapeur intact**. Mur X = 0 = membrane ; lambris posé après l'escalier.
- **Plafond** : Z 2775 au mur, 3225 à X 1150, 2925 à X 500 ; interpolation = hypothèse d'Henri. Mezzanine (relevé au mètre 16/12, V8) : dessus 2030, CP 14, rive au mur 1905, S1 dessous 1934, **S1 épaisseur 35 en Y**, **S1 suit Π (pas droite)**, **R1 80 mm Z 1980–2060** porte la mezzanine ; ne pas « corriger » 1905/2030.
- **Frigo Beldeko encastrable sous plan 595×545×818** (notice reçue 16/12 : niche 600 × ≥ 550 × 820-900, ventilation frontale > 200 cm² par le socle), pas de façade décor, pieds au plus bas, **avant à X 600, arrière à X 55**, touche CL2 (Y −345→250), jeu 64 sous le plan et 19 sous Tv4 (37 sous les pièces plates), charnière à droite (côté évier) ; **prise accessible en permanence (pas derrière le frigo), socle dégagé, AP1 à Y −350 (niche de 600)**. **Fenêtres** Fen-C (Y −915→−195) et Fen-S (Y 867→1428) : dans le plan du mur (X < 0), hors collision ; escalier s'arrête à Y 850.
- **D07 VALIDÉ 16/12 : appui de Tv4 côté escalier = pied visible AP2** (sapin 27×45, X 555–600, Y 263–290, Z 0–837, dans l'interstice Y 250–300 entre frigo et escalier, à peindre comme l'escalier ; compression directe, aucune charge sur colle). Tv4 reste prolongée à Y 300 et bute sur Ta14 (positionnement seulement, plus un appui). Écartés : about sur Ta14 seul, équerre cachée (traction dans M4), cornière. **Reste à définir** : vis de liaison haute (Tv4) et basse (sol) de AP2. **Rail Tv4 sur chant 27×45 (VALIDÉ 16/12)** : X 573–600, Z 837–882, jeu 19 au frigo ; dégagement de la notice à confirmer (V18).
- **Évier (D15, VALIDÉ 17/12 ; positions VALIDÉES 20/12, cotes → `EVIER` dans model.py)** : évier posé sur le plan, bac côté cloison SDB à 40 de la cloison (jeu avant de 40 au chant du plan), égouttoir (paillasse, sans profondeur) côté frigo ; Fen-C ouvrante limitée à 50°, ni tablette ni store ; robinet col de cygne sous h ≤ 302 + 0,84·x (x = distance au mur) ; eau et évacuation par le bas de la cloison SDB (double paroi de 50, CP 5) ; **plomberie et électricité hors dossier**. Cotes relevées 19-20/12 : évier 757 × 450, profondeur du bac 250, appui du rebord 12 mm, égouttoir 320 (côté frigo) / bac 437 (côté cloison). **Positions (20/12)** : contour X 110→560, Y −880→−123 ; découpe du bac seule (traversante) X 122→548, Y −868→−455 (426 × 413) ; **rainure en U sous la paillasse** (languette, fermée sur 3 côtés, bord extérieur sur la ligne de découpe : X 122 et 548, Y −455→−135 ; largeur et profondeur à relever) ; dessous du bac ≈ Z 650 ; perçage du robinet ø35 à X 75, Y −661,5 (socle ≤ ø60, fixation sous le plan ≤ ø56, robinet de 300 de haut) ; contrôles dans `check.py`. Détail : `noyau/DECISIONS.md`.
- **Meuble cuisine (D16, VALIDÉ 18/12)** : structure A = cadre sapin et chutes, autoportant ; façade = deux portes (ni tiroirs ni ouvert) ; évier de 2 kg ; aucune charnière en stock. **PROPOSÉS, à géométriser (D19)** : AP1 = pied avant côté frigo, AP3 (nom provisoire) = pied avant côté cloison, un pied arrière sous L7 (contre le pare-vapeur, sans vis dans la membrane) ; bas et côté cloison libres pour la bonde. Détail : `noyau/DECISIONS.md`.
- **W1/W2 (D04, VALIDÉ 20/12 : option A)** : 1 vis 4×50 chacune en biais **≈ 17°** (limite 21°, marge de pointe 6,4 sous M4) depuis le dessus de PTa (X 500 et 560, Y ≈ 280) + colle PU ; essai sur chute de CP bouleau 21 avant perçage (V3).
- **PROPOSÉ v14** : **convention de comptage 85 boîtes (PL1/PL2 comprises ; 83 sans, AP2 comprise)**, toujours préciser laquelle.

## 3. État (10 lignes)
1. **v14** : modèle, noyau, contrôles et générateur dans le dépôt (étiquette `v14`) ; ossature recalée sur le relevé D02 corrigé des 19 et 20/12 (cotes : `OSSATURE`, `FENETRES`).
2. **Modèle** : 85 boîtes, 0 collision, vis 5×80 = 19, 5×70 = 23, 4×60 = 4, 4×50 = 3, 4×40 = 3, 4×25 = 4, 4×30 = 4, 3 paumelles. `tools/check.py` le vérifie.
3. **Non géométrisés (OUVERT)** : AP1, Tv5 (V16/V17), meuble cuisine/évier (KC5, KC6, V26 ; KC1, KC2, KC7 tranchés le 17/12 par D15, KC3 et KC4 le 18/12 par D16 : cadre sapin à deux portes ; évier positionné le 20/12 ; restent la languette de l'évier (hauteur, épaisseur) et la référence du robinet).
4. **Générateur PDF complet** (`gen/`) : tous les chapitres écrits (`python3 gen/build.py --status`), 60 pages, 2 passes (sommaire, ch. 7), 0 chevauchement, une astérisque par V (contrôle intégré). Rendu de test relu par planches ; **aucun PDF livré** (feu vert attendu). Limites : mise en page des vues à affiner (cotes partielles, vues petites), couverture/perspectives en axonométrie, photo du nez non incluse, pièces de tiroirs et épaisseurs = hypothèses (marquées), calepinage par rangées sans optimisation (chutes élevées).
5. **Prochaine action proposée** (ordre voulu par Henri, 18/12) : décisions sans dépendance D06, D09 à D14 (D03, D04, D08, D15 et D16 faites) ; PDF final **seulement sur feu vert**.

**Décisions en attente d'Henri :** liste ordonnée D01–D29 dans `noyau/DECISIONS.md` (ne lire que la fiche traitée et le tableau de suivi).

## 4. Pièges (liste de contrôle)
**Géométrie/modèle**
- [ ] Niches : lister les 4 côtés et faces ouvertes ; niche au sol = plancher. Pas de J nord sur C8, pas de Tm7/Tm8.
- [ ] Ne pas dessiner S1 droite ; mezzanine 2030 (pas 2025).
- [ ] Au-dessus du frigo (818) : jeu 64 sous le plan ; Tv4 sur chant 45 (jeu 19), autres pièces ≤ 27 (jeu 37), pieds du frigo au plus bas. Tout ajout près du frigo → collision.
- [ ] CL2 au sol ; seuls J8/J9 (Y ≈ 63–250) posent sur le plan ; ne pas recopier « Y 0–265 ».
- [ ] Montants atteignables dans Y −920→250 : MC1 et MC2 seulement (pas V1).
- [ ] Plan en 18 : Ta14 sans contact avec l'avancée ; N4 non masqué.
- [ ] Fenêtres = plan du mur, jamais dans le volume ; invisibles sur SUD/NORD/DESSUS.
- [ ] Au droit de l'évier le mur est vide : ni traverse ni montant à hauteur du plan.
- [ ] Pièces obliques (PL, TQ1, M8, E3-E5) : boîtes englobantes → faux positifs ; paires admises CL2/FM2, TQ1/PL1, TQ1/PL2.
- [ ] Chaque extrémité d'un rail/lisse a un appui réel (Tv4 ne touche pas Tv6).
- [ ] Ne pas mesurer des pixels d'un dessin d'Henri : cotes écrites seulement.
- [ ] Longueurs de vis = épaisseurs traversées (TQ1 → 4×60 ; platine+TQ1 → 4×25 ; W1/W2 pointe au-dessus de Z 879).
- [ ] Ordre de pose : une pièce collée sur une autre doit déjà exister.
**Dessin**
- [ ] EST : mezzanine à droite ; NORD : mur à droite (x = −X) ; DESSUS : SDB en haut, polygone mezzanine du côté Y < Π.
- [ ] Astérisques posées à l'exécution, en deux passes, une seule par V.
- [ ] Dessins démarrent à 0,13 ; pas de graduations hors limites (fixer les ticks) ; pas de `twinx` avec aspect égal (utiliser `secondary_xaxis`).
- [ ] Aucun tasseau/taquet visible ni espace visible panneau/plancher (vérifier SUD, EST, NORD).
- [ ] Noms de lignes de tableau ≠ noms de pièces (« N1 », « S1 à S15 »).
**Procédure**
- [ ] Collision (avec enveloppes de tiroirs CT1–CT3) avant toute génération ; contrôle de chevauchement + contrôle visuel de chaque page ; 26 lignes au chap. 7, une astérisque par V.
- [ ] Un complément ou une pièce nouvelle : vérifier les noms existants (R1, V10–V15…).
- [ ] Ne pas élargir quand Henri demande un point ; ne plus générer les plans séparés (fusionnés dans le PDF).

## 5. Vigilances V1–V26 (texte complet : `model/vigilances.json`)
<!-- VIG:BEGIN -->
| Réf. | Sujet | Statut |
|---|---|---|
| V1 | fond des niches N1 et N2 (planchers E7, E8) | À VÉRIFIER |
| V2 | avancée du plan de travail et ouverture nord de N4 (17 mm) | À VOIR PLUS TARD |
| V3 | liaison M4 / plan de travail (W1, W2) | À VÉRIFIER |
| V4 | rigidité de la volée 1 sans les joues J1, J2, J4 | À VÉRIFIER |
| V5 | platines dépassant au-dessus de M8 | À VÉRIFIER |
| V6 | longueur des vis basses des platines | À VÉRIFIER |
| V7 | linteau de J6 de 15 | À VÉRIFIER |
| V8 | cotes de la mezzanine (relevées au mètre le 16/12) | À VÉRIFIER |
| V9 | jeu entre FM3 et la porte PP | À VÉRIFIER |
| V10 | fixation de Tm6 | À VÉRIFIER |
| V11 | liaisons Lc2 et Lc3 | À VÉRIFIER |
| V12 | fixation de TQ1 sous M8 | À VÉRIFIER |
| V13 | vis de sol des lisses | À VÉRIFIER |
| V14 | plan de travail porteur | À VÉRIFIER |
| V15 | garde-corps / main courante | À VOIR PLUS TARD |
| V16 | descente de charges de J8 et J9 sur le plan de travail | À VÉRIFIER |
| V17 | appui avant de Tv4 au-dessus du frigo : portée et flèche | À VÉRIFIER |
| V18 | jeu et ventilation du frigo | À VÉRIFIER |
| V19 | étanchéité de la découpe d'évier et des chants | À VÉRIFIER |
| V20 | vissage dans un CP à noyau de peuplier | À VÉRIFIER |
| V21 | fixation de L7 dans l'ossature | À VÉRIFIER |
| V22 | finition du plan non choisie | OUVERT |
| V23 | données du CP okoumé du plan | À VÉRIFIER |
| V24 | relevé d'ossature, reste à confirmer | OUVERT |
| V25 | tiroir T1 (bas) et lisse L2 | À VÉRIFIER |
| V26 | meuble cuisine et fenêtres — données et décisions manquantes (mis à jour 18/12, D16) | OUVERT |
<!-- VIG:END -->

## 6. Comment travailler avec ce pack
- `model/model.py` : pièces (ID → groupe, matériau, désignation, boîte, rôle), ossature, fenêtres, fixations/vis, mezzanine. **Modifier par remplacement ciblé** ; puis `python3 tools/check.py`.
- `gen/build.py --status` liste les chapitres FAIT/STUB ; `--only 1.4,4.5 -o t.pdf` teste un chapitre ; relecture visuelle par **planches de 4 pages**.
- Le détail historique (journaux des décisions, annexes A/B, anciens extraits) est dans `archives/` (en local chez Henri) : ne le demander que pour retrouver *pourquoi* une décision a été prise.
- Les scripts ne persistent pas d'un chat à l'autre : Henri rejoint le dépôt (ou je le clone).
