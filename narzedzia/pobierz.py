#!/usr/bin/env python3
"""Pobiera materiały CA80 do archiwum.

Użycie (z katalogu głównego repozytorium):
    python3 narzedzia/pobierz.py --zrodlo bienata
    python3 narzedzia/pobierz.py --zrodlo klonca80
    python3 narzedzia/pobierz.py --zrodlo elektroda --cookies cookies-elektroda.txt
    python3 narzedzia/pobierz.py --zrodlo microgeek --cookies cookies-microgeek.txt
    python3 narzedzia/pobierz.py --zrodlo youtube          # wymaga yt-dlp
    python3 narzedzia/pobierz.py --zrodlo wszystko --cookies cookies.txt

Załączniki z elektroda.pl (i części microgeek.eu) wymagają zalogowania.
Wyeksportuj ciasteczka z przeglądarki do pliku w formacie Netscape
(np. rozszerzeniem „Get cookies.txt LOCALLY”) i podaj go w --cookies.
Pliku z ciasteczkami NIE dodawaj do repozytorium (jest w .gitignore).

Skrypt używa tylko biblioteki standardowej Pythona 3.8+. Pliki już
pobrane są pomijane, więc można go uruchamiać wielokrotnie.
"""
import argparse
import csv
import hashlib
import html.parser
import http.cookiejar
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.parse
import urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
UA = "Mozilla/5.0 (archiwum CA80; +https://github.com/PAMPKIN/Archiwum_MIK_CA80)"
PAUZA = 1.0  # sekundy między zapytaniami – nie obciążamy cudzych serwerów


def opener(cookies=None):
    handlers = []
    if cookies:
        jar = http.cookiejar.MozillaCookieJar(cookies)
        jar.load(ignore_discard=True, ignore_expires=True)
        handlers.append(urllib.request.HTTPCookieProcessor(jar))
    op = urllib.request.build_opener(*handlers)
    op.addheaders = [("User-Agent", UA)]
    return op


def pobierz(op, url, cel, oczekiwany_html=False):
    """Zapisuje url do pliku cel (ścieżka względna). Zwraca True, gdy plik jest na dysku."""
    sciezka = os.path.join(ROOT, cel)
    if os.path.exists(sciezka) and os.path.getsize(sciezka) > 0:
        return True
    os.makedirs(os.path.dirname(sciezka), exist_ok=True)
    try:
        with op.open(url, timeout=120) as r:
            typ = r.headers.get("Content-Type", "")
            if "text/html" in typ and not oczekiwany_html:
                print(f"  ! {url} zwrócił stronę HTML (brak zalogowania?) – pomijam")
                return False
            tmp = sciezka + ".part"
            with open(tmp, "wb") as f:
                shutil.copyfileobj(r, f)
            os.replace(tmp, sciezka)
    except Exception as e:  # noqa: BLE001 – raportujemy i idziemy dalej
        print(f"  ! {url}: {e}")
        return False
    finally:
        time.sleep(PAUZA)
    print(f"  + {cel}")
    return True


class Linki(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.a, self.img = [], []

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "a" and d.get("href"):
            self.a.append(d["href"])
        if tag == "img" and d.get("src"):
            self.img.append(d["src"])


def bezpieczna_nazwa(s):
    s = re.sub(r"[^A-Za-z0-9._-]+", "_", s).strip("_")
    return s[:120] or "plik"


def zrodlo_manifest(op, zrodlo):
    with open(os.path.join(ROOT, "narzedzia", "manifest.csv"), encoding="utf8") as f:
        wiersze = [w for w in csv.DictReader(f) if w["zrodlo"] == zrodlo]
    ok = sum(pobierz(op, w["url"], w["plik_docelowy"]) for w in wiersze)
    print(f"{zrodlo}: {ok}/{len(wiersze)} plików")


def zrodlo_bienata(op):
    baza = "http://bienata.kabema.waw.pl/"
    strony = ["ca801", "ca802", "ca803", "ca804", "ca805", "ca806", "ca807",
              "ca808", "ca809", "ca8010", "ca8011", "ca8012", "ca8013", "ca8014"]
    for s in strony:
        url = baza + s + ".php"
        cel = f"materialy/bienata/{s}.html"
        if not pobierz(op, url, cel, oczekiwany_html=True):
            continue
        p = Linki()
        p.feed(open(os.path.join(ROOT, cel), encoding="utf8", errors="replace").read())
        for link in p.img + p.a:
            pelny = urllib.parse.urljoin(url, link)
            host = urllib.parse.urlparse(pelny).netloc
            if host not in ("bienata.kabema.waw.pl", "bienata.waw.pl"):
                continue
            if not re.search(r"\.(jpe?g|png|gif|pdf|wav|mp3|zip|asm|hex|bin)$", pelny, re.I):
                continue
            sciezka = urllib.parse.urlparse(pelny).path.lstrip("/")
            pobierz(op, pelny, f"materialy/bienata/{sciezka}")


def zrodlo_klonca80(op):
    feed = "https://klonca80.blogspot.com/feeds/posts/default?alt=json&max-results=500"
    with op.open(feed, timeout=120) as r:
        dane = json.load(r)
    wpisy = dane["feed"].get("entry", [])
    spis = []
    for e in wpisy:
        url = next(l["href"] for l in e["link"] if l["rel"] == "alternate")
        data = e["published"]["$t"][:10]
        tytul = e["title"]["$t"]
        nazwa = data + "_" + bezpieczna_nazwa(url.rsplit("/", 1)[-1].replace(".html", ""))
        katalog = f"materialy/klonca80/{nazwa}"
        tresc = e["content"]["$t"]
        p = Linki()
        p.feed(tresc)
        lokalne = {}
        for i, src in enumerate(p.img):
            if "googleusercontent" not in src and "bp.blogspot" not in src:
                continue
            duzy = re.sub(r"/s\d+(-[a-z0-9-]+)?/", "/s0/", src)  # oryginalna rozdzielczość
            roz = os.path.splitext(urllib.parse.urlparse(src).path)[1] or ".jpg"
            cel = f"{katalog}/img_{i:03d}{roz}"
            if pobierz(op, duzy, cel) or pobierz(op, src, cel):
                lokalne[src] = os.path.basename(cel)
        for src, plik in lokalne.items():
            tresc = tresc.replace(src, plik)
        os.makedirs(os.path.join(ROOT, katalog), exist_ok=True)
        with open(os.path.join(ROOT, katalog, "index.html"), "w", encoding="utf8") as f:
            f.write(f"<!doctype html><meta charset=utf-8><title>{tytul}</title>"
                    f"<h1>{tytul}</h1><p>{data} · oryginał: <a href='{url}'>{url}</a></p>{tresc}")
        spis.append(f"| {data} | [{tytul}]({nazwa}/index.html) | [oryginał]({url}) |")
    with open(os.path.join(ROOT, "materialy/klonca80/README.md"), "w", encoding="utf8") as f:
        f.write("# Kopia bloga klonca80.blogspot.com\n\n| Data | Wpis | Źródło |\n|---|---|---|\n")
        f.write("\n".join(spis) + "\n")
    print(f"klonca80: {len(wpisy)} wpisów")


def zrodlo_youtube():
    if not shutil.which("yt-dlp"):
        print("youtube: brak yt-dlp (pip install yt-dlp) – pomijam")
        return
    with open(os.path.join(ROOT, "narzedzia", "manifest.csv"), encoding="utf8") as f:
        wiersze = [w for w in csv.DictReader(f) if w["zrodlo"] == "youtube"]
    for w in wiersze:
        cel = os.path.join(ROOT, w["plik_docelowy"])
        os.makedirs(cel, exist_ok=True)
        subprocess.call(["yt-dlp", "--no-overwrites", "--write-info-json", "--write-thumbnail",
                         "--write-subs", "--write-auto-subs", "--sub-langs", "pl,en",
                         "-f", "bv*[height<=720]+ba/b[height<=720]",
                         "-o", os.path.join(cel, "%(title)s [%(id)s].%(ext)s"), w["url"]])


def sumy_kontrolne():
    wynik = []
    for kat in ("materialy", "dokumentacja", "rom"):
        for d, _, pliki in os.walk(os.path.join(ROOT, kat)):
            for p in sorted(pliki):
                sc = os.path.join(d, p)
                h = hashlib.sha256(open(sc, "rb").read()).hexdigest()
                wynik.append(f"{h}  {os.path.relpath(sc, ROOT)}")
    with open(os.path.join(ROOT, "SHA256SUMS"), "w") as f:
        f.write("\n".join(sorted(wynik, key=lambda x: x.split('  ')[1])) + "\n")
    print(f"SHA256SUMS: {len(wynik)} plików")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--zrodlo", required=True,
                    choices=["bienata", "klonca80", "elektroda", "microgeek", "youtube", "wszystko"])
    ap.add_argument("--cookies", help="plik cookies.txt (format Netscape) dla stron wymagających logowania")
    a = ap.parse_args()
    zrodla = ["bienata", "klonca80", "elektroda", "microgeek", "youtube"] if a.zrodlo == "wszystko" else [a.zrodlo]
    for z in zrodla:
        print(f"== {z}")
        if z == "bienata":
            zrodlo_bienata(opener())
        elif z == "klonca80":
            zrodlo_klonca80(opener())
        elif z in ("elektroda", "microgeek"):
            if z == "elektroda" and not a.cookies:
                print("elektroda: potrzebny --cookies (załączniki tylko dla zalogowanych) – pomijam")
                continue
            zrodlo_manifest(opener(a.cookies), z)
        elif z == "youtube":
            zrodlo_youtube()
    sumy_kontrolne()


if __name__ == "__main__":
    sys.exit(main())
