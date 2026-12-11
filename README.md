# Archiwum MIK CA80

Zbiór materiałów o **CA80** – edukacyjnym mikrokomputerze na procesorze Z80 (U880), zaprojektowanym przez **Stanisława Gardynika** i sprzedawanym przez jego firmę MIK jako zestaw do samodzielnego montażu od 1984 r., razem z serią zeszytów MIK uczących elektroniki i programowania. Archiwum gromadzi w jednym miejscu książki, schematy, obrazy ROM, programy, zdjęcia i odnośniki rozproszone po forach, blogach i repozytoriach.

## Co tu jest

| Katalog / plik | Zawartość |
|---|---|
| [`dokumentacja/MIK/`](dokumentacja/MIK) | Skany zeszytów MIK: MIK05B (schematy starego CA80), MIK08 (listing monitora, dwie wersje). Po pobraniu dojdą skany MIK01–MIK11 z elektrody. |
| [`rom/`](rom) | 12 obrazów EPROM: monitor CA80 (kilka wersji), C800, C930, warianty z RTC, ROM klonu CloneFactory – z opisem i sumami SHA-1. |
| [`zrodla/`](zrodla) | 19 repozytoriów GitHub innych autorów (bienata, Zegar/CloneFactory, technic0, andrzejlisek, Kris Sekula, lskrzypczak, Roman-tor…) – forki na tym koncie + skrypt klonujący. |
| [`katalog/elektroda.md`](katalog/elektroda.md) | 113 załączników z wątku „komputer MIK CA80 – reanimacja” (schematy, ROM-y, skany MIK, nagrania kaset, RS-232…). |
| [`katalog/microgeek.md`](katalog/microgeek.md) | 38 tematów i 113 załączników z microgeek.eu (MikSID, CA82, magnetofon, LCD, flash, SDCC…). |
| [`katalog/klonca80-blog.md`](katalog/klonca80-blog.md) | Spis 114 wpisów bloga Sławka Zegara „Klon CA80”. |
| [`katalog/bienata.md`](katalog/bienata.md) | Strona taszy/bienaty o CA80 i lista zeszytów MIK01–MIK11. |
| [`katalog/youtube.md`](katalog/youtube.md) | 17 filmów o CA80. |
| [`katalog/inne.md`](katalog/inne.md) | Artykuły, Hackaday, Hackster i inne odnośniki. |
| [`narzedzia/`](narzedzia) | `pobierz.py` – pobiera wszystkie skatalogowane pliki; `manifest.csv` – lista plików do pobrania; `klonuj_zrodla.sh` – klonuje repozytoria źródłowe. |

## Pobieranie brakujących plików

Katalogi z `katalog/` zawierają linki do każdego pliku oraz miejsce, w które trafi on w archiwum. Żeby je ściągnąć:

```bash
python3 narzedzia/pobierz.py --zrodlo bienata      # strona bienaty: HTML, zdjęcia, audio
python3 narzedzia/pobierz.py --zrodlo klonca80     # blog: wpisy + zdjęcia w pełnej rozdzielczości
python3 narzedzia/pobierz.py --zrodlo elektroda --cookies cookies.txt   # wymaga zalogowania
python3 narzedzia/pobierz.py --zrodlo microgeek --cookies cookies.txt
python3 narzedzia/pobierz.py --zrodlo youtube      # wymaga yt-dlp
./narzedzia/klonuj_zrodla.sh                       # repozytoria GitHub do zrodla/
```

`cookies.txt` to ciasteczka zalogowanej sesji wyeksportowane z przeglądarki w formacie Netscape; plik jest w `.gitignore`. Skrypt na koniec tworzy `SHA256SUMS`.

Uwaga na rozmiar: pełne skany MIK z elektrody to ok. 1 GB (trzy wersje tego samego kompletu). Pojedyncze pliki mieszczą się w limicie GitHuba (100 MB), ale całość warto przejrzeć przed wypchnięciem i ewentualnie zostawić tylko wersję pełnej rozdzielczości.

## Stan archiwum

- [x] Repozytoria GitHub: 19 znalezionych, 10 skopiowanych jako forki, 9 czeka na fork (GitHub ograniczył tempo) – [`zrodla/README.md`](zrodla/README.md).
- [x] Obrazy ROM i skany MIK05B/MIK08 w repozytorium.
- [x] Pełne katalogi: elektroda, microgeek, klonca80, bienata, YouTube.
- [ ] Pliki z elektrody i microgeek (wymagają zalogowania).
- [ ] Kopia stron bienaty i bloga klonca80 ze zdjęciami.
- [ ] Kopie filmów YouTube.

## Prawa autorskie

Zeszyty MIK, schematy i oprogramowanie monitora CA80 są dziełami Stanisława Gardynika / firmy MIK. Materiały z repozytoriów i blogów należą do ich autorów i są objęte licencjami podanymi w źródłach (np. CloneFactory i technic0 – MIT, andrzejlisek – GPL-3.0). Archiwum ma charakter historyczny i niekomercyjny; jeśli jesteś właścicielem praw i chcesz usunięcia materiału, otwórz issue.

## Podziękowania

Materiały zebrali i udostępnili przede wszystkim: Sławek Zegar (CloneFactory, blog Klon CA80), tasza/bienata, damik i uczestnicy wątku na elektroda.pl, Andrzej Lisek, Przemek Jaworski (technic0), Kris Sekula, Łukasz Skrzypczak, Roman-tor, kecajtop, Stefan Woronkiewicz.
