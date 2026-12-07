# Meine Projekte – Startseite

https://bermaro.github.io/

- Die Seite fragt nach einem Passwort. Die Liste in `data.json` ist verschlüsselt (AES-256-GCM, Schlüssel aus dem Passwort per PBKDF2). Ohne Passwort ist nichts lesbar.
- Bearbeitet wird auf der privaten Claude-Seite (Knopf „Bearbeiten“). Ein täglicher Abgleich um 21:13 Uhr verschlüsselt die Liste neu und legt sie hier als `data.json` ab.
- `tools/verschluesseln.py` erzeugt `data.json` aus der Liste.
- `projects.json` wird nicht mehr benutzt.
