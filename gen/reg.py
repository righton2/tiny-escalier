"""Registre des chapitres : réf -> (titre, fonction(n)->pages, tardif). Un chapitre « tardif » est reconstruit après
la 1re passe (il dépend de la pagination : sommaire, chapitre 7)."""
from collections import OrderedDict
CH = OrderedDict()
def chap(ref, titre, late=False):
    def d(f): CH[ref] = (titre, f, late); return f
    return d
def stub(ref, titre): CH[ref] = (titre, None, False)

# Les 4 documents (17/12/2026) : lettre -> (nom, chapitres dans l'ordre). Un chapitre = un seul document.
LIMINAIRES = ("0c", "0s", "0l")
VOLS = OrderedDict([
    ("A", ("Plans et légendes", "0c,0s,0l,1.1,1.2,1.3,1.4,1.5,1.6,1.7,2.1,2.2,4.1,4.2,4.3,4.4,4.6")),
    ("B", ("Débit et achats", "0c,0s,4.5,5.1,5.2,5.3")),
    ("C", ("Fabrication et pose", "0c,0s,0l,3.1,3.2,3.3,3.4,3.5,6")),
    ("D", ("Suivi", "0c,0s,4.7,7")),
])
