"""Registre des chapitres : réf -> (titre, fonction(n)->pages, tardif). Un chapitre « tardif » est reconstruit après
la 1re passe (il dépend de la pagination : sommaire, chapitre 7)."""
from collections import OrderedDict
CH = OrderedDict()
def chap(ref, titre, late=False):
    def d(f): CH[ref] = (titre, f, late); return f
    return d
def stub(ref, titre): CH[ref] = (titre, None, False)
