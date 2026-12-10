#!/usr/bin/env python3
"""Copie les horaires du tableau de bord Wix dans outils/horaires-wix.json.

La source des horaires est le tableau de bord Wix : collections « Horaires » (7 lignes, une par
jour) et « Exceptions » (fermetures, horaires spéciaux, annonces). Le site les relit à chaque
visite (assets/js/site.js) : changer une heure dans le tableau de bord suffit.

Ce script en prend une copie pour le générateur : premier affichage de la page, données
structurées pour les moteurs de recherche, lecteurs sans script. À lancer avant generer.py.
Il lit comme un visiteur anonyme, avec l'identifiant public du site (aucun secret).

usage : python3 -I outils/horaires_wix.py [racine du dépôt]
"""
import datetime
import json
import re
import sys
import urllib.request
from pathlib import Path

RACINE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import wix_headless as WH  # noqa: E402

API = "https://www.wixapis.com"


def appel(chemin, corps, jeton=None):
    entetes = {"Content-Type": "application/json"}
    if jeton:
        entetes["Authorization"] = jeton
    req = urllib.request.Request(API + chemin, data=json.dumps(corps).encode("utf-8"), headers=entetes, method="POST")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def hm(v):
    """« 14:30 », « 14h30 », « 14 h », « 2:30 pm » → « 14:30 » ; vide si illisible."""
    m = re.match(r"\s*(\d{1,2})\s*(?:[:hH.]\s*(\d{2})?)?", str(v or ""))
    if not m:
        return ""
    h, mi = int(m.group(1)), int(m.group(2) or 0)
    if re.search(r"p\.?\s*m", str(v), re.I) and h < 12:
        h += 12
    return f"{h:02d}:{mi:02d}" if h <= 23 and mi <= 59 else ""


def jour_iso(v):
    if isinstance(v, dict):
        v = v.get("$date")
    v = str(v or "")
    return v[:10] if re.match(r"\d{4}-\d{2}-\d{2}", v) else ""


def lire(collection, jeton):
    return [x.get("data") or {} for x in appel("/wix-data/v2/items/query", {"dataCollectionId": collection, "query": {"paging": {"limit": 100}}}, jeton).get("dataItems", [])]


def main():
    jeton = appel("/oauth2/token", {"clientId": WH.CLIENT_ID, "grantType": "anonymous"})["access_token"]
    horaires = []
    for d in lire("Horaires", jeton):
        try:
            n = int(d.get("numero"))
        except (TypeError, ValueError):
            continue
        if not 1 <= n <= 7:
            continue
        ligne = {"jour": n % 7, "ouvert": bool(d.get("ouvert"))}
        a, b, a2, b2 = hm(d.get("debut")), hm(d.get("fin")), hm(d.get("debut2")), hm(d.get("fin2"))
        if a and b:
            ligne["debut"], ligne["fin"] = a, b
        if a2 and b2:
            ligne["debut2"], ligne["fin2"] = a2, b2
        if d.get("surRendezVous"):
            ligne["surRendezVous"] = True
        horaires.append(ligne)
    if not horaires:
        raise SystemExit("La collection « Horaires » est vide ou illisible : la copie n'est pas modifiée.")
    ordre = [1, 2, 3, 4, 5, 6, 0]
    horaires.sort(key=lambda l: ordre.index(l["jour"]))
    exceptions = []
    for d in lire("Exceptions", jeton):
        du = jour_iso(d.get("du"))
        if not du:
            continue
        x = {"du": du, "au": jour_iso(d.get("au")) or du, "ferme": bool(d.get("ferme"))}
        a, b = hm(d.get("debut")), hm(d.get("fin"))
        if a and b:
            x["debut"], x["fin"] = a, b
        if jour_iso(d.get("afficherDes")):
            x["afficherDes"] = jour_iso(d.get("afficherDes"))
        for cle in ("messageEn", "messageFr"):
            if d.get(cle):
                x[cle] = str(d[cle])
        exceptions.append(x)
    exceptions.sort(key=lambda x: x["du"])
    copie = {
        "_info": "Copie des collections Wix « Horaires » et « Exceptions », écrite par outils/horaires_wix.py. Ne pas modifier à la main : les horaires se changent dans le tableau de bord Wix.",
        "fuseau": "Europe/Paris",
        "maj": datetime.date.today().isoformat(),
        "horaires": horaires,
        "exceptions": exceptions,
    }
    cible = RACINE / "outils" / "horaires-wix.json"
    cible.write_text(json.dumps(copie, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"horaires copiés depuis Wix : {len(horaires)} jours, {len(exceptions)} exception(s) → {cible.relative_to(RACINE)}")


if __name__ == "__main__":
    main()
