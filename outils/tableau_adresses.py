"""Tableau des redirections pour Lisa (lettre du 10 décembre 2026, R5) : ancienne adresse ; nouvelle adresse ; type ; langue.
Usage : python3 -I outils/tableau_adresses.py <racine-site>
Lit vercel.json (écrit par generer.py) et écrit deux fichiers dans outils/adresses/ :
  redirections-R5.csv          les redirections demandées par la lettre (R1 à R4)
  redirections-hors-liste.csv  les anciennes adresses du site actuel trouvées en le parcourant, absentes de la liste de Lisa
"""
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import seo as SEO  # noqa: E402

SITE = Path(sys.argv[1]).resolve()
regles = json.loads((SITE / "vercel.json").read_text(encoding="utf-8"))["redirects"]
pages = {r["destination"] for r in json.loads((SITE / "vercel.json").read_text(encoding="utf-8"))["rewrites"]}

def nu(a):
    return a[3:] if a.startswith("/fr/") else a

def lisible(a):
    return re.sub(r":[a-z_]+\*", "…", a)

def langue(a):
    return "FR" if a == "/fr" or a.startswith("/fr/") else "EN"

maquette = set(SEO.MAQUETTE_V8) | set(SEO.MAQUETTE_V8_FR) | set(SEO.ANCIENNES_MAQUETTE) | set(SEO.ANCIENNES_MAQUETTE_FR)
groupes = {"R2": [], "R1": [], "R3": [], "R4": [], "hors": []}
for r in regles:
    s, d = r["source"], r["destination"]
    assert r["statusCode"] == 301, r
    if nu(s) in SEO.SECTION_3 or s in SEO.SECTION_3:
        groupes["R2"].append((s, d))
    elif "/blog/" in s:
        groupes["R3"].append((s, d))
    elif "/product-page/" in s:
        groupes["R4"].append((s, d))
    elif s.endswith(".html") or s in maquette or (s[:-5] if s.endswith(".html") else s) in maquette:
        groupes["R1"].append((s, d))
    else:
        groupes["hors"].append((s, d))

sortie = SITE / "outils" / "adresses"
sortie.mkdir(parents=True, exist_ok=True)
def ecrire(nom, lignes):
    with open(sortie / nom, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["ancienne adresse", "nouvelle adresse", "type", "langue"])
        for s, d in lignes:
            w.writerow([lisible(s), lisible(d), "301", langue(s)])
    return len(lignes)

n1 = ecrire("redirections-R5.csv", groupes["R2"] + groupes["R1"] + groupes["R3"] + groupes["R4"])
n2 = ecrire("redirections-hors-liste.csv", groupes["hors"])
print("redirections-R5.csv :", n1, "lignes ·", {k: len(v) for k, v in groupes.items() if k != "hors"})
print("redirections-hors-liste.csv :", n2, "lignes")
