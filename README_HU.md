# QIDI Box External Spool Fix – magyar útmutató

## Aktuális kiadás

[![Release](https://img.shields.io/badge/Release-v0.2.0--beta-orange)](https://github.com/Blackthunder-project/QIDI-Box-External-Spool-Fix/releases/tag/v0.2.0-beta)
[![Tests](https://github.com/Blackthunder-project/QIDI-Box-External-Spool-Fix/actions/workflows/tests.yml/badge.svg?branch=beta)](https://github.com/Blackthunder-project/QIDI-Box-External-Spool-Fix/actions)
![License](https://img.shields.io/badge/License-MIT-green)
![Firmware](https://img.shields.io/badge/QIDI%20Firmware-1.7.3-blue)

### Letöltés

[v0.2.0-beta telepítőcsomag letöltése](https://github.com/Blackthunder-project/QIDI-Box-External-Spool-Fix/releases/tag/v0.2.0-beta)

[Aktuális béta forráskód megtekintése](https://github.com/Blackthunder-project/QIDI-Box-External-Spool-Fix/tree/beta)

### Jelenlegi funkciók

- Automatikus telepítés és eltávolítás
- Automatikus konfigurációs biztonsági mentés
- SHA256 alapú firmware-kompatibilitási ellenőrzés
- Fűtőegységek és üresjárati állapot ellenőrzése
- Dupla telepítés elleni védelem
- Automatikus visszaállítási kísérlet hiba esetén
- GitHub Actions: 9/9 sikeres automatizált teszt
- Magyar és angol dokumentáció

### Kompatibilitás

- Nyomtató: QIDI Plus 4
- Gyári firmware: 1.7.3
- QIDI Box: 1 darab

**Kísérleti béta verzió – nem stabil kiadás.**

A javítás egyetlen fizikai nyomtatón került tesztelésre.
Független hőbiztonsági vizsgálat nem történt.

A main ág a korábbi fejlesztői változatot tartalmazza.
Az aktuális béta verzióhoz a fenti letöltési linket használd.

A telepítés előtt olvasd el a teljes dokumentációt.

---


**v0.1.0-beta – nem hivatalos, kísérleti javítás.**

Egyetlen Plus 4 gépen, egy Box mellett tesztelt kerülőmegoldás. Klipper: `v0.12.0-65-g96ab9069-dirty`. A Qidi firmware pontos verziója még nincs dokumentálva.

A hiba: `BOX_TEMP_SET VT3=0` parancsnál a firmware egy szóközt tartalmazó filament-hozzárendelésből nem létező Box-adagolót keres. A modul kizárólag egyetlen nulla célhőmérsékletű paraméter, letiltott Box, egy csatlakoztatott Box, üres hozzárendelés és létező Box-fűtőobjektum mellett állítja közvetlenül nullára a Box célhőmérsékletét. A többi esetben a gyári parancs fut. A gyári hővédelmi konfigurációt nem módosítja, de a teljes gyári belső működés nem ismert. Egy párhuzamos szárítás megszakadhat.

A kézi telepítési és eltávolítási parancsok az angol README.md fájlban találhatók. Csak álló, nem szárító nyomtatón, biztonsági mentés után telepítsd. A már telepített modult ne írd felül. A tesztelés legyen felügyelt; váratlan fűtés, mozgás vagy hiba esetén állítsd le. A hővédelmet ne kapcsold ki.

Firmware-frissítés után nem garantált a kompatibilitás. A saját printer.cfg, teljes napló, sorozatszámok, jelszavak és gyári binárisok nem részei a nyilvános csomagnak.

A tesztek állapota: TEST_REPORT.md. Amíg a függő tesztek nem sikeresek, a fizikailag kikapcsolt Box melletti külső tekercses nyomtatás a már ismert kerülőmegoldás (a Boxot még a nyomtató indítása előtt kapcsold ki).
