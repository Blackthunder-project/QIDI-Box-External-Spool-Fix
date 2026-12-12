# QIDI Box External Spool Fix – magyar útmutató

**v0.1.0-beta – nem hivatalos, kísérleti javítás.**

Egyetlen Plus 4 gépen, egy Box mellett tesztelt kerülőmegoldás. Klipper: `v0.12.0-65-g96ab9069-dirty`. A Qidi firmware pontos verziója még nincs dokumentálva.

A hiba: `BOX_TEMP_SET VT3=0` parancsnál a firmware egy szóközt tartalmazó filament-hozzárendelésből nem létező Box-adagolót keres. A modul kizárólag egyetlen nulla célhőmérsékletű paraméter, letiltott Box, egy csatlakoztatott Box, üres hozzárendelés és létező Box-fűtőobjektum mellett állítja közvetlenül nullára a Box célhőmérsékletét. A többi esetben a gyári parancs fut. A gyári hővédelmi konfigurációt nem módosítja, de a teljes gyári belső működés nem ismert. Egy párhuzamos szárítás megszakadhat.

A kézi telepítési és eltávolítási parancsok az angol README.md fájlban találhatók. Csak álló, nem szárító nyomtatón, biztonsági mentés után telepítsd. A már telepített modult ne írd felül. A tesztelés legyen felügyelt; váratlan fűtés, mozgás vagy hiba esetén állítsd le. A hővédelmet ne kapcsold ki.

Firmware-frissítés után nem garantált a kompatibilitás. A saját printer.cfg, teljes napló, sorozatszámok, jelszavak és gyári binárisok nem részei a nyilvános csomagnak.

A tesztek állapota: TEST_REPORT.md. Amíg a függő tesztek nem sikeresek, a fizikailag kikapcsolt Box melletti külső tekercses nyomtatás a már ismert kerülőmegoldás (a Boxot még a nyomtató indítása előtt kapcsold ki).
