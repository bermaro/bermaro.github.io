#!/usr/bin/env python3
"""Verschlüsselt die Startseiten-Liste für bermaro.github.io.
Aufruf: python3 verschluesseln.py <eingabe.json> <ausgabe data.json> <passwort>
Eingabe: {"folders":[{"id","name","order"}], "items":[{"name","url","desc","folder","fav","order"}], "stand":"TT.MM.JJJJ"}
Ausgabe: {"v":2,"iter":...,"salt":...,"iv":...,"ct":...} (zlib-gepackt, AES-256-GCM, Schlüssel per PBKDF2-SHA256)
"""
import base64, hashlib, json, os, sys, zlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

ITER = 310000
# Fester Salt, damit gespeicherte Anmeldungen nach jedem Abgleich gültig bleiben.
SALT = hashlib.sha256(b"bermaro.github.io startseite v1").digest()[:16]


def main():
    src, dst, pw = sys.argv[1], sys.argv[2], sys.argv[3]
    data = json.load(open(src, encoding="utf-8"))
    plain = zlib.compress(json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode("utf-8"), 9)
    salt, iv = SALT, os.urandom(12)
    key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITER).derive(pw.encode("utf-8"))
    ct = AESGCM(key).encrypt(iv, plain, None)
    b = lambda x: base64.b64encode(x).decode()
    json.dump({"v": 2, "iter": ITER, "salt": b(salt), "iv": b(iv), "ct": b(ct)}, open(dst, "w"))
    print("ok", len(data.get("items", [])), "Einträge")


if __name__ == "__main__":
    main()
