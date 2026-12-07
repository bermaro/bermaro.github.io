# Meine Projekte – Startseite

Adresse: https://bermaro.github.io/

Die Seite liest alle Einträge aus `projects.json`. Neues Projekt = eine neue Zeile in der Liste `projekte`.

## Aufbau eines Eintrags

```json
{"name": "Latein-Lern-App", "url": "https://...", "beschreibung": "Kurzer Satz", "kategorie": "Berater & Tools", "icon": "🏛️", "favorit": true, "hinzugefuegt": "2026-12-07"}
```

- `kategorie`: eine aus der Liste `kategorien` oben in der Datei (neue Kategorie geht auch, sie erscheint dann automatisch).
- `favorit`: `true` = erscheint oben unter ⭐ Favoriten.
- `url` leer lassen = Karte wird gestrichelt als "Link fehlt" angezeigt.

## Regeln für Claude-Sitzungen, die hier eintragen

1. `projects.json` frisch lesen (aktuellen SHA holen), nichts anderes ändern.
2. Gibt es schon einen Eintrag mit gleichem Namen oder gleicher URL, diesen aktualisieren statt doppelt anlegen.
3. Gültiges JSON behalten (Kommas!), eine Zeile pro Eintrag.
4. Commit-Nachricht: `Startseite: <Projektname> eingetragen`.
