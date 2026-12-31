# Notizen für Claude

Dieses Repo ist öffentlich. Hier liegt nur, was der TV-Homescreen über die Pflanzen wissen muss.

- Der TV liest `https://raw.githubusercontent.com/saendele/tv-homescreen/main/pflanzen.json`, ohne Anmeldung. Die Datei muss darum auf `main` liegen.
- Ein geplanter Ablauf liest jeden Abend die Sammlung `plants` der Pflanzen-App (nur lesend), ruft `python3 abgleich.py dokumente.jsonl` auf und pusht `pflanzen.json`.
- Commits unter neutralem Namen und neutraler Adresse, damit keine private Adresse öffentlich wird.
- Keine Standorte, Notizen, Personennamen, Fotos, Schlüssel oder Teile der TV-App hier ablegen.
- Format: `{stand, pflanzen: [{id, name, spitz, last, snooze, winter, sommer, bild, r, size, off}]}`. `bild` ist der Name einer Bilddatei, die in der TV-App steckt. Fehlt sie dort, zeigt der TV die Pflanze ohne Bild.
- Deutsch mit Schweizer Schreibweise (ss statt ß).
