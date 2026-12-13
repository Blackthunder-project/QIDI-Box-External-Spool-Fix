# QIDI Box External Spool Fix – magyar útmutató

**v0.2.0-beta – nyilvános béta, a beta.2 változat tesztelt programfájljaival, nem hivatalos, nem stabil kiadás.**

A külső tekercses `BOX_TEMP_SET` hiba kerülőmegoldása. Az eddig vizsgált gép: QIDI Plus 4, gyári 1.7.3 firmware, egy Box, Klipper `v0.12.0-65-g96ab9069-dirty`. Más környezet nem igazolt. A telepítő négy gyári fájl SHA256 értékét ellenőrzi, a kijelzőn látható firmware-verziót a felhasználó igazolja. A hash-egyezés nem jelent teljes kompatibilitási garanciát.

A 2067 bájtos javítómodul bájtszinten azonos a nyomtatón tesztelttel. Kizárólag egyetlen nulla célértékű VT-paraméter, letiltott Box, egy Box, üres filament-hozzárendelés és létező fűtőobjektum mellett állítja nullára a Box célhőmérsékletét. A többi esetben a gyári parancs fut. A párhuzamos szárítás megszakadhat. A hővédelmi konfiguráció változatlan, de a teljes biztonság nem függetlenül igazolt.

## Tesztelés
Ha az azonos javítás már működik, nem szükséges újratelepíteni. A README.md szerinti csak olvasó hash-, fűtés- és fájlazonosság-ellenőrzéseket végezd el. A Box legyen bekapcsolva, a nyomtató álljon, minden fűtés és szárítás legyen kikapcsolva. Csak sikeres ellenőrzés után futtasd új telepítéshez a `bash install.sh`, eltávolításhoz a `bash uninstall.sh` parancsot. Megerősítés: `YES`. A szkriptek mentést készítenek, és indítási hiba esetén visszaállítást kísérelnek meg. A telepítő meglévő modult nem ír felül; az eltávolító csak egyező modult töröl. Eltérő modul inaktívan megmarad. A nyomtatón ne idézz elő szándékosan hibát a visszaállítás tesztelésére.

Ellenőrizd a friss naplóbejegyzéseket és a `ready` állapotot. A további próbák a TEST_REPORT.md fájlban találhatók. Váratlan mozgás vagy fűtés esetén állítsd le. A hővédelmet ne módosítsd. Firmware-frissítés után a kompatibilitást újra kell ellenőrizni. A teljes printer.cfg, naplók, eszközazonosítók, jelszavak és gyári binárisok nem publikálhatók a csomag részeként. Hiba esetén a README.md visszaállítási útmutatóját kövesd.

## Ismert jelenség
Az első újraindításkor egyszer „System abnormal” üzenet jelent meg, később nem ismétlődött. Oka nem igazolt. Tartós figyelmeztetés, nem ready állapot vagy bekapcsolt Box mellett hiányzó friss aktiválási napló esetén ne nyomtass. Ha induláskor nincs Box-parancs, a modul inaktív marad a Klipper következő újraindításáig. A menet közbeni csatlakoztatás nem tesztelt.
