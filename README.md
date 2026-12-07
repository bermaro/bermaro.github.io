# Meine Projekte – Startseite

https://bermaro.github.io/

- Die Seite fragt nach einem Passwort. Die Liste in `data.json` ist verschlüsselt (AES-256-GCM, Schlüssel aus dem Passwort per PBKDF2). Ohne Passwort ist nichts lesbar.
- Bearbeitet wird direkt auf der Seite (Stern, „Bearbeiten“, „+ Neu“). Gespeichert wird über die GitHub-API mit einem Schlüssel, der selbst verschlüsselt in `data.json` liegt.
- Ein täglicher Abgleich um 21:13 Uhr fügt neue Projekte hinzu (`tools/startseite.py hinzufuegen`). Bestehendes ändert er nie.
- `projects.json` und `tools/verschluesseln.py` werden nicht mehr benutzt.
