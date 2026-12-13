# M04 · Megbeszélés felvétele az Android-naptárba

Az eredeti kliensben a megnyitott megbeszéléshez az állapot és az AI-eredmények tartoztak. A részletek most egy új Naptáresemény kártyát is tartalmaznak. A választott időpont a készülék időzónájában jelenik meg. A cím és a megadott időpontok az Android naptárűrlapjára kerülnek. Menteni vagy kilépni ott lehet. Egy visszatérés önmagában nem jelent sikeres mentést.

## Fordítás és indítás

1. Csomagold ki a projektet. Android Studio → File → Open → az M04 mappa, ahol a settings.gradle.kts található. Használj JDK 17-et, Android SDK Platform 35 és Build Tools 35.0.0 csomagot. Az első Gradle Sync internetet igényel. A projekt Gradle 8.9, AGP 8.7.3 és Kotlin 2.0.21 verzióval készült.
2. Válassz Android 8.0 vagy újabb készüléket vagy emulátort. Az első két próbához legyen rajta eseménybeszúrást kezelő naptár. Android Studio Run, vagy PowerShellben az M04 gyökérből .\gradlew.bat :app:assembleDebug. A várt kimenet app/build/outputs/apk/debug/app-debug.apk.
3. A mellékelt külön teszt-APK közvetlenül is használható. A saját debug kulcsoddal fordított verzió aláírása más lesz. A két változatot külön emulátoron érdemes kipróbálni.
4. A Windows gépen fusson az oktatói .NET API és az OmegaAI. Android Studio emulátorban az API alapcíme http://10.0.2.2:5200. Az API-kapcsolat ellenőrzése után jelentkezz be a saját SQLite tesztfiókkal. Fizikai eszközön csak megbízható teszthálózaton elérhető .NET címet használj. Az OmegaAI-kulcs a szerveren marad.
5. Megbeszélések → Megnyitás → Naptáresemény. Ellenőrizd a kezdést, add meg az időtartamot és esetleg egy rövid megjegyzést. Hozzáadás a naptárhoz → ellenőrzés → mentés vagy elvetés. A tesztadatok ne tartalmazzanak személyes vagy bizalmas szöveget.

## Módosítások

- MainActivity.kt – a lista és a feltöltés átadja a címet és időt a részletekhez. A calendarCard a GET /api/meetings/{id} válaszában talált kezdést részesíti előnyben. Ha csak a lista vagy a létrehozás ideje ismert, a felhasználó ellenőrizheti és javíthatja. Az alapértelmezett 60 perc becslés, 1–1440 percre állítható. Hibás időnél nincs külső hívás. A hálózati hibát a meglévő kliens mutatja. Sikertelen betöltéskor az Állapot frissítése újra kérheti az adatot.
- CalendarTime.kt – ISO 8601 időpontból abszolút kezdés és befejezés. Az eltolás nélküli idő helyi. Óraátállításkor a nem létező és kétértelmű helyi időt elutasítja, ilyenkor adj meg pontos UTC-eltolást. A befejezést eltelt percekből számolja, így átléphet a következő napra.
- AndroidManifest.xml – elfordításkor és képernyőméret-változáskor megmarad a kitöltött nézet. A naptárból visszatérve nincs ismételt automatikus indítás. Folyamatkilövés után a kliens újra belépést kér, a piszkozat nincs lemezre mentve.
- Intent.ACTION_INSERT és CalendarContract.Events.CONTENT_URI nyitja meg a külső szerkesztőt. Az alkalmazás csak az eredeti INTERNET engedélyt használja. A naptárhoz nincs közvetlen írás vagy olvasás. Az átiratot, összefoglalót és bejelentkezési adatokat a naptár nem kapja meg.
- tools/CalendarTimeTest.kt – hét önálló Kotlin-ellenőrzés. A gradlew, gradlew.bat és gradle/wrapper/gradle-wrapper.jar a Gradle 8.9 indításához került be.
- Az eredeti README_HU.md és BUILD_STATUS_HU.txt a kiinduló kiadásra vonatkozik.

## Elvégzett ellenőrzés

A forrás Kotlin 2.0.21 fordítóval, JVM 17 célverzióval, az Android 35 android.jar ellen fordult. A teszt-APK aapt2, D8, zipalign és apksigner segítségével készült. A csomag v2 és v3 aláírása ellenőrizve. Ez közvetlen SDK-fordítás volt. A teljes Android Studio Gradle build és a készülékes futás külön ellenőrzendő. Az eredeti statusBarColor használata elavulási figyelmeztetést ad.

A hét JVM-próba sikeres. Ellenőrzött esetek: éjféli napváltás, azonos UTC és helyi eltolásos időpont, tavaszi hiányzó idő, őszi kétértelmű idő, óraátállításon átnyúló időtartam, nulla perc és hibás dátum. Futtatás önálló Kotlin fordítóval a projekt gyökeréből

    kotlinc app/src/main/java/hu/omegacode/meetingnotes/CalendarTime.kt tools/CalendarTimeTest.kt -include-runtime -d calendar-test.jar
    java -jar calendar-test.jar

## Készülékes jegyzőkönyv – kitöltendő a tényleges próba után

Készülék / emulátor, Android-verzió, dátum és időzóna …………………………

| Próba | Művelet | Elvárt eredmény | Tényleges eredmény |
|---|---|---|---|
| M04-T01 | Saját megbeszélés, 2026-12-12T10:00+01:00, 45 perc, Próba megjegyzés, budapesti időzóna | Helyes cím, 10.00–10.45 és megjegyzés a naptárban. Visszalépés mentés nélkül nem hoz létre eseményt. | Még ellenőrizendő |
| M04-T02 | Europe/Budapest, 2026-12-12T22:45Z, 60 perc | December 12. 23.45 és december 13. 00.45 a naptárban | Az időszámítás JVM-en sikeres, a naptár ellenőrizendő |
| M04-T03 | Naptárkezelő nélküli tesztemulátoron nyomd meg a gombot | Nincs naptáralkalmazás üzenet, az app használható marad | Még ellenőrizendő |
| M04-T04 | Fordítsd el az eszközt a megjegyzés beírása után, majd nyisd meg és vesd el a naptárt | Megmarad a piszkozat, nincs ismételt esemény vagy automatikus mentés | Még ellenőrizendő |

Bemutatóhoz mutasd meg a kiinduló részleteket, az új kártyát, majd a kitöltött naptárt éjféli példával és a hiányzó naptár üzenetét. Készíts 2–4 saját képernyőképet vagy rövid videót. Az eredményeket a próbák után rögzítsd.
