"""v8.9 · Taille intermédiaire des images, pour les téléphones.

Constat de l'audit : entre la petite taille (640 ou 800) et la grande (1600), il n'y avait rien. Un téléphone à écran
dense (iPhone : 3 points par pixel) prenait donc presque toujours la grande. Ce script ajoute :
  - œuvres : <id>-1100.webp (plus grand côté 1100 px), à partir de la version « hd » si elle existe, sinon de la 1600 ;
  - photos : <nom>-1200.webp (plus grand côté 1200 px), à partir de la 1600.
Les tailles sont inscrites dans outils/medias.json ; le générateur les ajoute aux « srcset ».

Une image dont la grande taille dépasse à peine la taille intermédiaire (moins de 25 %) n'en reçoit pas.

Usage : python3 -I outils/tailles_intermediaires.py <racine du site>      (sans effet sur les images déjà faites)
"""
import json
import sys
from pathlib import Path

from PIL import Image

ICI = Path(__file__).resolve().parent
SITE = Path(sys.argv[1]).resolve()
IMG = SITE / "assets" / "img"
MED = json.loads((ICI / "medias.json").read_text(encoding="utf-8"))


def reduire(source, cible, cote, qualite):
    im = Image.open(source)
    icc = im.info.get("icc_profile")
    im = im.convert("RGB")
    w, h = im.size
    if max(w, h) < cote * 1.25:  # la grande taille est à peine plus grande : une taille intermédiaire n'apporterait rien
        return None
    k = cote / max(w, h)
    im = im.resize((max(1, round(w * k)), max(1, round(h * k))), Image.LANCZOS)
    kw = {"quality": qualite, "method": 6}
    if icc:
        kw["icc_profile"] = icc
    im.save(cible, "WEBP", **kw)
    return list(im.size)


faits = 0
for oid, m in MED["oeuvres"].items():
    if "1600" not in m:
        continue
    cible = IMG / "oeuvres" / f"{oid}-1100.webp"
    if "1100" in m and cible.exists():
        continue
    source = IMG / "oeuvres" / (f"{oid}-hd.webp" if "hd" in m and (IMG / "oeuvres" / f"{oid}-hd.webp").exists() else f"{oid}-1600.webp")
    t = reduire(source, cible, 1100, 82)
    if t:
        m["1100"] = t
        faits += 1
for cle, m in MED["photos"].items():
    if "1600" not in m:
        continue
    nom = cle.replace("/", "-")
    cible = IMG / "photos" / f"{nom}-1200.webp"
    if "1200" in m and cible.exists():
        continue
    t = reduire(IMG / "photos" / f"{nom}-1600.webp", cible, 1200, 80)
    if t:
        m["1200"] = t
        faits += 1
(ICI / "medias.json").write_text(json.dumps(MED, ensure_ascii=False, indent=1), encoding="utf-8")
print("tailles intermédiaires créées :", faits)
