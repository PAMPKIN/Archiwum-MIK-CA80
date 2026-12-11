#!/usr/bin/env bash
# Klonuje wszystkie repozytoria źródłowe CA80 do katalogu zrodla/ w zarchiwizowanych wersjach.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p zrodla
clone() { # url katalog commit
  if [ ! -d "zrodla/$2/.git" ]; then git clone --quiet "$1" "zrodla/$2"; fi
  git -C "zrodla/$2" checkout --quiet "$3" && echo "OK  $2 @ ${3:0:8}"
}
clone https://github.com/PAMPKIN/ca80-bienata-CA80 bienata__CA80 5565ca7b8a0b7a48b9a37d0f5f72f0577ab1effc
clone https://github.com/PAMPKIN/ca80-bienata-CA80_sdcc bienata__CA80_sdcc 8b8c9f56e8f4386e8834de7312af67de71884dc9
clone https://github.com/PAMPKIN/ca80-ZegarNotAvailable-CloneFactory ZegarNotAvailable__CloneFactory 691ebaf4bb403923d53cdac3fd4778cc2c5f91fd
clone https://github.com/PAMPKIN/ca80-ZegarNotAvailable-KlonCA80 ZegarNotAvailable__KlonCA80 d58d31aa8d18076a9eeade0ff641bff3a2b26e44
clone https://github.com/PAMPKIN/ca80-ZegarNotAvailable-CA80-na-RC2014 ZegarNotAvailable__CA80-na-RC2014 5f2bddd6699b6f3e2abfa1538b19968ae12cf40e
clone https://github.com/ZegarNotAvailable/Bootloader-CA80-for-RC2014 ZegarNotAvailable__Bootloader-CA80-for-RC2014 5249d4a43901f3322e84ddbb863df5b48d62a80e
clone https://github.com/ZegarNotAvailable/MPR121 ZegarNotAvailable__MPR121 6e7b23b00841b57b6f1d10eac592f133ab9f7752
clone https://github.com/ZegarNotAvailable/CA80-as-wash-maschine-controler ZegarNotAvailable__CA80-as-wash-maschine-controler 6859827e95fd078e1bd31817f77b216e0a580131
clone https://github.com/ZegarNotAvailable/DS3231-setting-for-CA80-bootloader ZegarNotAvailable__DS3231-setting-for-CA80-bootloader 35cfad4ac1edbac07045e27a5b0690ef61d11d1b
clone https://github.com/PAMPKIN/ca80-technic0-CA80 technic0__CA80 28128861cf591860a951bf949ba126a54b05b41f
clone https://github.com/PAMPKIN/ca80-andrzejlisek-CA80 andrzejlisek__CA80 6e8e634cd759d6fb59baf2b4e1845e93ebb9cdee
clone https://github.com/PAMPKIN/ca80-Kris-Sekula-CA80 Kris-Sekula__CA80 bca7d546482825d469dd0ba0a91e7c11d286fef7
clone https://github.com/PAMPKIN/ca80-kecajtop-CA80 kecajtop__CA80 40c2bcbf2819b416e9ea1bebfa3221d3623716f5
clone https://github.com/PAMPKIN/ca80-stewor-ca80 stewor__ca80 26c97f0f35f90e88190e1f6bf1017ad6378273b4
clone https://github.com/lskrzypczak/caloSharp lskrzypczak__caloSharp 4c8bc2452265f1ca3aac6499f6dfdf13b030a2c6
clone https://github.com/lskrzypczak/CA80_FreeRTOS lskrzypczak__CA80_FreeRTOS 45e8be3d1ee9331a6d64c8ada2f71fe5a5d00785
clone https://github.com/lskrzypczak/CA80_HD44780_kbd_stuff lskrzypczak__CA80_HD44780_kbd_stuff f44c84e2147b643601e19f0775d14afae46d4698
clone https://github.com/Roman-tor/CA80-soft Roman-tor__CA80-soft 8922be7991a75eb74275763decdd2159021585aa
clone https://github.com/Roman-tor/programy-magazyn-w-CA80 Roman-tor__programy-magazyn-w-CA80 63e5d5a8d0a30302cef80a1248b94cc1e4cd4471
