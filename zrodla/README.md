# Źródła na GitHubie

Repozytoria innych autorów dotyczące CA80. Te oznaczone ✅ mają kopię (fork) na koncie PAMPKIN – zachowują pełną historię i autorstwo. Pozostałe (⏳) czekają na fork, bo GitHub chwilowo ograniczył tempo tworzenia forków; do tego czasu link prowadzi do oryginału.

Uwaga techniczna: to repozytorium używa formatu obiektów SHA-256, a repozytoria źródłowe SHA-1, więc Git nie pozwala dodać ich jako submodułów. Zamiast tego poniżej jest commit, który został zarchiwizowany, a `narzedzia/klonuj_zrodla.sh` klonuje wszystkie do `zrodla/` dokładnie w tych wersjach.

| Repozytorium | Kopia | Commit | Opis |
|---|---|---|---|
| [bienata/CA80](https://github.com/bienata/CA80) | ✅ [fork](https://github.com/PAMPKIN/ca80-bienata-CA80) | `5565ca7b8a` | Programy w asemblerze Z80 (SB-Assembler) – przykłady użycia procedur monitora, termometr TLC549, CTC/RGB, hex2wav, ładowarki (Arduino/PC). Autorka: tasza/bienata. |
| [bienata/CA80_sdcc](https://github.com/bienata/CA80_sdcc) | ✅ [fork](https://github.com/PAMPKIN/ca80-bienata-CA80_sdcc) | `8b8c9f56e8` | Programowanie CA80 i CA82 w C (SDCC) – crt0, NMI, przerwania. |
| [ZegarNotAvailable/CloneFactory](https://github.com/ZegarNotAvailable/CloneFactory) | ✅ [fork](https://github.com/PAMPKIN/ca80-ZegarNotAvailable-CloneFactory) | `691ebaf4bb` | Kompletny klon CA80 na RCBus: schematy PDF, Gerbery, BOM-y, ROM-y, MSID, CA80-mini, CA80-Cube, tester Z80, skany MIK05B i MIK08 (licencja MIT). |
| [ZegarNotAvailable/KlonCA80](https://github.com/ZegarNotAvailable/KlonCA80) | ✅ [fork](https://github.com/PAMPKIN/ca80-ZegarNotAvailable-KlonCA80) | `d58d31aa8d` | CA80-mini, CA80 bez ROM, MIK89-EXT – schematy i Gerbery. |
| [ZegarNotAvailable/CA80-na-RC2014](https://github.com/ZegarNotAvailable/CA80-na-RC2014) | ✅ [fork](https://github.com/PAMPKIN/ca80-ZegarNotAvailable-CA80-na-RC2014) | `5f2bddd669` | CA80 na platformie RC2014: moduły CPU, SYS-IO, boot, flash, MIK89, LCD; kody HEX. |
| [ZegarNotAvailable/Bootloader-CA80-for-RC2014](https://github.com/ZegarNotAvailable/Bootloader-CA80-for-RC2014) | ⏳ | `5249d4a439` | Bootloader (Z80-MBC2) ładujący ROM CA80 do RAM. |
| [ZegarNotAvailable/MPR121](https://github.com/ZegarNotAvailable/MPR121) | ⏳ | `6e7b23b008` | 24-klawiszowa klawiatura dotykowa do CA80 (MPR121). |
| [ZegarNotAvailable/CA80-as-wash-maschine-controler](https://github.com/ZegarNotAvailable/CA80-as-wash-maschine-controler) | ⏳ | `6859827e95` | CA80 jako sterownik pralki PS 663 S bio – historyczny projekt z lat 80. |
| [ZegarNotAvailable/DS3231-setting-for-CA80-bootloader](https://github.com/ZegarNotAvailable/DS3231-setting-for-CA80-bootloader) | ⏳ | `35cfad4ac1` | Ustawianie zegara DS3231 dla bootloadera CA80. |
| [technic0/CA80](https://github.com/technic0/CA80) | ✅ [fork](https://github.com/PAMPKIN/ca80-technic0-CA80) | `28128861cf` | Emulator CA80 w Pythonie, ROM-y monitora (CA80, CA80-OLD, C930, C800), deasemblacja szachów, dokumentacja (MIT). |
| [andrzejlisek/CA80](https://github.com/andrzejlisek/CA80) | ✅ [fork](https://github.com/PAMPKIN/ca80-andrzejlisek-CA80) | `6e8e634cd7` | Emulator CA80 (C++/Qt) z ROM-ami CA80/C930/C800 i ich modyfikacjami (GPL-3.0). |
| [Kris-Sekula/CA80](https://github.com/Kris-Sekula/CA80) | ✅ [fork](https://github.com/PAMPKIN/ca80-Kris-Sekula-CA80) | `bca7d54648` | Programowy I²C na 8255 i obsługa RTC – zmodyfikowany monitor (mygeekyhobby.com). |
| [kecajtop/CA80](https://github.com/kecajtop/CA80) | ✅ [fork](https://github.com/PAMPKIN/ca80-kecajtop-CA80) | `40c2bcbf28` | Projekt PCB CA80 w KiCad. |
| [stewor/ca80](https://github.com/stewor/ca80) | ✅ [fork](https://github.com/PAMPKIN/ca80-stewor-ca80) | `26c97f0f35` | Gra refleksowa CA80 w przeglądarce (JS) – https://stewor.github.io/ca80/. |
| [lskrzypczak/caloSharp](https://github.com/lskrzypczak/caloSharp) | ⏳ | `4c8bc24522` | cALo# – ładowarka Intel HEX do CA80 po porcie szeregowym (C#). |
| [lskrzypczak/CA80_FreeRTOS](https://github.com/lskrzypczak/CA80_FreeRTOS) | ⏳ | `45e8be3d1e` | Port FreeRTOS na CA80. |
| [lskrzypczak/CA80_HD44780_kbd_stuff](https://github.com/lskrzypczak/CA80_HD44780_kbd_stuff) | ⏳ | `f44c84e214` | Obsługa LCD HD44780 i klawiatury w CA80. |
| [Roman-tor/CA80-soft](https://github.com/Roman-tor/CA80-soft) | ⏳ | `8922be7991` | Programy dla CA80 (DS18B20, LCD, kalendarz) – ASM/HEX/BIN. |
| [Roman-tor/programy-magazyn-w-CA80](https://github.com/Roman-tor/programy-magazyn-w-CA80) | ⏳ | `63e5d5a8d0` | Program magazynowy dla CA80. |

Inne repozytoria Sławka Zegara, luźniej związane z CA80: [Cobra1-RCbus](https://github.com/ZegarNotAvailable/Cobra1-RCbus), [Easy-EEPROM-programmer](https://github.com/ZegarNotAvailable/Easy-EEPROM-programmer), [z80-tests](https://github.com/ZegarNotAvailable/z80-tests), [rc-fabgl](https://github.com/ZegarNotAvailable/rc-fabgl).
