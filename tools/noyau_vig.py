#!/usr/bin/env python3
"""Régénère la table des vigilances de noyau/NOYAU.md depuis model/vigilances.json (entre les marqueurs VIG)."""
import json, os, re
R = os.path.join(os.path.dirname(__file__), "..")
V = json.load(open(os.path.join(R, "model", "vigilances.json"), encoding="utf-8"))
t = "| Réf. | Sujet | Statut |\n|---|---|---|\n" + "\n".join(f"| {v['code']} | {v['titre']} | {v['statut']} |" for v in V)
p = os.path.join(R, "noyau", "NOYAU.md"); s = open(p, encoding="utf-8").read()
s = re.sub(r"(<!-- VIG:BEGIN -->).*?(<!-- VIG:END -->)", lambda m: m.group(1) + "\n" + t + "\n" + m.group(2), s, flags=re.S)
open(p, "w", encoding="utf-8").write(s); print("table vigilances mise à jour :", len(V), "lignes")
