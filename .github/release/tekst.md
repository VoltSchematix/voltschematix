**Windows:** download **VoltSchematix_…_x64-setup.exe** hieronder bij *Assets* en open het om te installeren.
Windows kan waarschuwen dat de uitgever onbekend is: klik dan op *Meer informatie* → *Toch uitvoeren*.
Het programma gebruikt WebView2 van Microsoft; dat zit in Windows 11 en in een bijgewerkte Windows 10. Start het niet, installeer dan de WebView2 Runtime: https://developer.microsoft.com/microsoft-edge/webview2

**Mac:** download **VoltSchematix_…_universal.dmg**, open het en sleep VoltSchematix naar de map *Programma's*.
De eerste keer vraagt macOS om toestemming: open het programma, klik op *Gereed*, ga naar *Systeeminstellingen* → *Privacy en beveiliging* en klik onderaan bij VoltSchematix op *Toch openen*. Daarna opent het gewoon.

Projecten (.vsx en .json) zijn uitwisselbaar tussen Windows, Mac en de online versie: https://voltschematix.github.io/voltschematix/

**Onderdelen (SBOM):** `sbom-windows.cdx.json`, `sbom-mac.cdx.json` (programma's) en `sbom-web.cdx.json` (ingebouwde bibliotheken), in CycloneDX-formaat.

**Controle (optioneel):** bij *Assets* staan `SHA256SUMS.txt` (Windows) en `SHA256SUMS-mac.txt` (Mac).
