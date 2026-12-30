#!/usr/bin/env python3
"""Werkzeug für die verschlüsselte Startseite bermaro.github.io (data.json).

Aufrufe:
  python3 startseite.py zaehlen     <data.json> <passwort>
      zeigt nur Anzahl Ordner/Projekte (nichts Geheimes)
  python3 startseite.py hinzufuegen <data.json> <neu.json> <passwort>
      neu.json = {"items":[{"id","name","url","desc","folder"}...], "prompt":"..."(optional)}
      Fügt nur Projekte hinzu, deren id, url oder Name noch nicht vorkommt und die nicht
      gelöscht wurden. Bestehendes wird nie geändert (außer "prompt", wenn angegeben).
      Schreibt data.json neu verschlüsselt zurück und meldet, was hinzukam.
  python3 startseite.py verschluesseln <klartext.json> <data.json> <passwort>
"""
import base64, datetime, hashlib, json, os, re, sys, zlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

ITER = 310000
SALT = hashlib.sha256(b"bermaro.github.io startseite v1").digest()[:16]
# Neue Projekte zu diesen Themen erscheinen zusätzlich in diesen Ordnern
THEMEN = {"social": r"social.?media|instagram|facebook|tiktok", "smarthome": r"smart.?(home|life)|mein zuhause|tuya|pawbby"}
b = lambda x: base64.b64encode(x).decode()


def key(pw, salt=SALT, it=ITER):
    return PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=it).derive(pw.encode("utf-8"))


def lesen(path, pw):
    e = json.load(open(path, encoding="utf-8"))
    plain = AESGCM(key(pw, base64.b64decode(e["salt"]), e["iter"])).decrypt(base64.b64decode(e["iv"]), base64.b64decode(e["ct"]), None)
    if e.get("v", 1) >= 2:
        plain = zlib.decompress(plain)
    return json.loads(plain.decode("utf-8"))


def schreiben(data, path, pw):
    plain = zlib.compress(json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode("utf-8"), 9)
    iv = os.urandom(12)
    ct = AESGCM(key(pw)).encrypt(iv, plain, None)
    json.dump({"v": 2, "iter": ITER, "salt": b(SALT), "iv": b(iv), "ct": b(ct)}, open(path, "w"))


def main():
    cmd = sys.argv[1]
    if cmd == "verschluesseln":
        schreiben(json.load(open(sys.argv[2], encoding="utf-8")), sys.argv[3], sys.argv[4])
        print("ok")
    elif cmd == "zaehlen":
        d = lesen(sys.argv[2], sys.argv[3])
        print(len(d.get("folders", [])), "Ordner,", len(d.get("items", [])), "Projekte, Stand", d.get("stand"), ", Schlüssel vorhanden:", bool(d.get("gh")))
    elif cmd == "hinzufuegen":
        path, neu, pw = sys.argv[2], json.load(open(sys.argv[3], encoding="utf-8")), sys.argv[4]
        d = lesen(path, pw)
        items = d.setdefault("items", [])
        folders = {f["id"] for f in d.get("folders", [])}
        removed = set(d.get("removed", []))
        ids = {i.get("id") for i in items}
        urls = {(i.get("url") or "").rstrip("/").lower() for i in items if i.get("url")}
        names = {(i.get("name") or "").strip().lower() for i in items}
        heute = datetime.date.today().isoformat()
        neu_liste = []
        for c in neu.get("items", []):
            u = (c.get("url") or "").rstrip("/").lower()
            n = (c.get("name") or "").strip().lower()
            if not n or c.get("id") in ids or c.get("id") in removed or (u and (u in urls or c.get("url") in removed)) or (not u and n in names):
                continue
            folder = c.get("folder") if c.get("folder") in folders else ("firma" if "firma" in folders else "")
            order = max([i.get("order", 0) for i in items if i.get("folder") == folder] + [0]) + 10
            it = {"id": c.get("id") or "n" + os.urandom(4).hex(), "name": c["name"].strip(), "url": c.get("url", ""), "desc": c.get("desc", ""),
                  "folder": folder, "fav": False, "order": order, "added": heute}
            text = it["name"] + " " + it["desc"]
            also = [f for f, muster in THEMEN.items() if f in folders and f != folder and re.search(muster, text, re.I)]
            if also: it["also"] = also
            items.append(it); ids.add(it["id"]); names.add(n)
            if u: urls.add(u)
            neu_liste.append(it)
        if neu.get("prompt"):
            d["prompt"] = neu["prompt"]
        d["stand"] = datetime.date.today().strftime("%d.%m.%Y")
        schreiben(d, path, pw)
        print("neu:", len(neu_liste))
        for it in neu_liste:
            print(" -", it["name"], "→", it["folder"])
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
