#!/usr/bin/env python3
"""Baut pflanzen.json für den TV aus den Dokumenten der Pflanzen-App.

Aufruf: python3 abgleich.py dokumente.jsonl
Eingabe: eine Zeile pro Pflanze, {"id": ..., "data": {...}}. Andere Zeilen werden übersprungen.
Übernommen werden nur die Felder, die der TV braucht. Standort, Notizen und Personen bleiben draussen.
"""
import datetime, json, re, sys, zoneinfo

DATUM = re.compile(r"\d{4}-\d\d-\d\d$")


def zahl(v, standard, lo, hi):
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) and lo <= v <= hi else standard


def text(v, n=40):
    return re.sub(r"[\x00-\x1f<>]", "", v)[:n] if isinstance(v, str) else ""


def datum(v):
    return v if isinstance(v, str) and DATUM.match(v) else ""


pflanzen = []
for zeile in open(sys.argv[1], encoding="utf-8"):
    try:
        d = json.loads(zeile)
        p = d["data"]
        if not isinstance(p, dict) or not text(p.get("name")) or not re.match(r"[\w-]{1,60}$", str(d["id"])):
            continue
    except (ValueError, KeyError, TypeError):
        continue
    bild = re.search(r"([a-z-]+)\.webp$", str(p.get("img") or ""))
    pflanzen.append((zahl(p.get("pos"), 99, 0, 999), {
        "id": d["id"], "name": text(p["name"]), "spitz": text(p.get("spitz")),
        "last": datum(p.get("last")), "snooze": datum(p.get("snooze")),
        "winter": zahl(p.get("winter"), 10, 1, 120), "sommer": zahl(p.get("sommer"), 7, 1, 120),
        "bild": bild.group(1) if bild else "", "r": zahl(p.get("r"), 0.85, 0.2, 3),
        "size": zahl(p.get("size"), 0.7, 0.2, 1), "off": zahl(p.get("off"), 0, 0, 0.5)}))

if not pflanzen:
    sys.exit("Keine Pflanzen gelesen, pflanzen.json bleibt unverändert.")
pflanzen.sort(key=lambda x: x[0])
heute = datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Zurich")).date().isoformat()
with open("pflanzen.json", "w", encoding="utf-8") as f:
    f.write('{"stand": "%s", "pflanzen": [\n' % heute)
    f.write(",\n".join(json.dumps(p, ensure_ascii=False) for _, p in pflanzen) + "\n]}\n")
print(len(pflanzen), "Pflanzen, Stand", heute)
