# Obrazy ROM

Zrzuty pamięci EPROM monitora CA80 i pokrewnych programów, zebrane z repozytoriów wymienionych w [`../zrodla/README.md`](../zrodla/README.md). Ten sam obraz występował w kilku miejscach – tu jest po jednej kopii (sprawdzone sumą SHA-1).

| Plik | Rozmiar | SHA-1 | Skąd | Opis |
|---|---|---|---|---|
| `CA80_monitor_8k.bin` | 8 KB | `0d6575eb25…` | technic0/CA80 (`software/monitor/CA80.BIN`), też w wątku elektroda (`CA80.BIN`) | Monitor CA80 – nowsza wersja (deasemblacja: `CA80_monitor_new_mik290.asm` w technic0/CA80) |
| `CA80_monitor_8k_stary.bin` | 8 KB | `db33cb2a84…` | technic0/CA80 (`CA80-OLD.BIN`), elektroda (`CA80-OLD.BIN`) | Starsza wersja monitora CA80 |
| `CA80_monitor_8k_wariant_andrzejlisek.bin` | 8 KB | `d0d56ff566…` | andrzejlisek/CA80 (`ROM/CA80.rom`) | Monitor 8 KB – wariant z emulatora A. Liska (inna suma niż powyżej) |
| `CA80_new_16k.bin` | 16 KB | `bb12d6a3d2…` | andrzejlisek/CA80 | Monitor + rozszerzenia, 16 KB |
| `CA80_new_16k_mod.bin` | 16 KB | `5477e87960…` | andrzejlisek/CA80 | j.w., zmodyfikowany przez autora emulatora |
| `C930_16k.bin` | 16 KB | `9d322c3673…` | andrzejlisek/CA80, technic0/CA80, elektroda (`C930.BIN`) | Rozszerzenie C930 |
| `C930_16k_mod.bin` | 16 KB | `86a438fcd0…` | andrzejlisek/CA80 | C930 zmodyfikowany |
| `C800_2k.bin` | 2 KB | `180fbc1ba8…` | andrzejlisek/CA80, technic0/CA80, elektroda (`C800.BIN`) | Rozszerzenie C800 (2 KB) |
| `CA80N_27C64_CloneFactory.bin` | 8 KB | `1c9cd7c0f4…` | ZegarNotAvailable/CloneFactory (`Bin/M27C64A@DIP28-CA80N.BIN`) | ROM do klonu CA80 (S. Zegar) |
| `CA80_U9_27128_RTC_v1.4_KrisSekula.bin` | 16 KB | `39582e0396…` | Kris-Sekula/CA80 | Monitor z obsługą RTC po I²C, EPROM 27128 |
| `CA80_U9_27256_RTC_v1.4_KrisSekula.bin` | 32 KB | `b35ff27525…` | Kris-Sekula/CA80 | j.w., EPROM 27256 |
| `szachy_program.bin` | 7,8 KB | `bbea38e1d2…` | technic0/CA80 (`software/chess`) | Program szachowy (deasemblacja w repozytorium źródłowym) |

Kolejne zrzuty (m.in. `ca80-2764-1wersja.BIN`, `ca80_nowy8k.bin`, `ca80_nowa_wersja.bin` 32 KB, `Ca80v2rs.BIN`, `C800_RS.BIN`, `ca80_bez_obudowy.bin`, `ca80_m_wolnik.bin`) są w wątku na elektrodzie – patrz [`../katalog/elektroda.md`](../katalog/elektroda.md). Po pobraniu trafią do `materialy/elektroda/`.
