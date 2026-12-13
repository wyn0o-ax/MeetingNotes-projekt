# W04 · Két megbeszélés összehasonlítása

A kiinduló kliens egy eredményt mutatott és egy átiratban tudott keresni. Az új Összehasonlítás menüpont két külön saját megbeszélés összesítőjét vagy átiratát rendezi egymás mellé. A közös szöveg változatlan, az eltérő szavak és írásjelek balra borostyán, jobbra zöld aláhúzást kapnak. Keskeny kijelzőn egymás alá kerül a két kártya.

## Helyi indítás

1. A kurzus MeetingNotesAPI és OmegaAI szolgáltatásait a kézikönyv szerint indítsd el. A webes funkció az eredeti API-t használja, szerveroldali kódcsere nélkül. A .NET állapotcíme http://localhost:5200/api/health/live.
2. A kicsomagolt W04 mappából futtasd a START_HTML5.bat fájlt Python 3-mal. Ha az 5500-as porton a régi frontend fut, azt előbb Ctrl+C-vel állítsd le. Nyisd meg a http://localhost:5500 címet. Ctrl+F5 után jelentkezz be a saját tesztfiókkal.
3. Az Új megbeszélés oldalon készíts két saját tesztfeldolgozást eltérő címmel. Várd meg mindkettő befejezését. Az OmegaAI közvetlen tesztjei nem feltétlenül szerepelnek a bejelentkezett felhasználó listájában.
4. Összehasonlítás → két külön cím → Összehasonlítás. Válts Átiratra. A Lista frissítése törli a kijelölést és ismét lekéri a saját listát.

## Módosítások és adatút

- index.html – új navigáció, két címkézett választó, típusváltó és élő visszajelzés.
- css/site.css – a fájl végén a cmp kezdetű stílusok adják a kártyákat, kiemelést és a mobilnézetet.
- js/app.js – a W04 blokk kezeli a listát, a két kérést, az eltéréseket és a megjelenítést. A nav, showLogin és setupListeners köti a klienshez. A config.js változatlan.
- tesztek/check.py – automatikus, elkülönített böngészőteszt szintetikus válaszokkal. A képek ezen futásból származnak.

GET /api/meetings adja a választható elemeket. Az azonosító csak ebből a listából választható, a helyben elrejtett tételek kimaradnak. Két párhuzamos GET indul az /api/meetings/{id}/summary vagy /api/meetings/{id}/transcript útvonalra a meglévő sütis munkamenettel. A tulajdonjogot a szervernek is ellenőriznie kell. A régi válaszok sorszám alapján kiesnek, a nézet bezárásakor a szöveg törlődik. A két szöveget nem mentjük helyi tárba. 401 esetén a meglévő belépési folyamat fut. 403, 404, üres válasz vagy hálózati hiba esetén nem marad kinn félrevezető előző eredmény.

A matchTokens először a közös elejét és végét keresi meg. A maradékban a leghosszabb közös részsorozatot számolja. 1 500 000 cella felett memóriaigényes mátrix helyett növekvő pozíciók szerint párosít. Ez ismétlődő kifejezéseknél nem mindig minimális eltérést ad. A szavak kis- és nagybetűi számítanak. A térközök nem növelik az eltérésszámot. A showDiff kizárólag szövegcsomópontokba írja a tartalmat, a Markdown-jeleket is szövegként hasonlítja össze.

## Ellenőrzés

Python 3 mellett a tesztfüggőség telepítése és futtatása a W04 mappából

    python -m pip install playwright
    python -m playwright install chromium
    python tesztek/check.py

A teszt elfogja a hálózati kéréseket. A három PNG újragenerálódik. A valós helyi szerverrel külön végezd el a fenti bejelentkezési és összehasonlítási próbát.

| Eset | Bemenet és elvárás | Chromium eredménye |
|---|---|---|
| T01 | Két külön ID, azonos összesítők. Nulla kiemelés. | Sikeres, T01.png |
| T02 | Péntek helyett hétfő, időpont- és névváltás. Mindkét oldal jelöl. | Sikeres, T02.png |
| T03 | HTML-nek látszó kép és eseménykezelő. A szöveg látható, kép és kódfuttatás nincs. | Sikeres, T03.png |
| T04 | A második dokumentum 404-et ad. A tartalom eltűnik és üzenet jelenik meg. | Sikeres |
| T05 | Azonos azonosító kiválasztása. A gomb letiltva marad. | Sikeres |
| T06 | Átiratra váltás, 390 px széles ablak. Nincs vízszintes túlfutás. | Sikeres |

A bemutatón először az eredeti Átiratok és összesítők oldalt mutasd meg, majd ugyanazon fiók két feldolgozását az új nézetben. A tesztképek fiktív adatokat tartalmaznak.
