# VoltSchematix – wat is nieuw · nouveautés · what's new

## 1.0.11

### Nederlands

**Eendraadschema**
- **Vermogenschakelaar** als nieuwe soort beveiliging: als hoofdbeveiliging van een bord, in de voeding, bij *Vóór dit bord* en bij een kring. Wisselen gaat met dezelfde knoppen als tussen automaat, differentieel en differentieelautomaat. Gegevens: polen, nominale stroom (ook boven 63 A), instelbare stroom Ir en onderbrekingsvermogen, elk met een oogje. Tekening: schakelaar met een klein vierkantje op het mes, tekst bv. "4P - 250A Ir 200A 25kA".
- **Kortsluitvermogen** ook bij een differentieel en bij een automaat in de voeding van een bord (kadertje, zoals bij de kringen). Standaard verborgen; zet het oogje aan om het te tonen.
- **Curve bij een differentieel** (bv. "4P - B 40A"), met een oogje, standaard verborgen.
- **Vóór dit bord**: elk gegeven heeft nu een oogje (type, gevoeligheid, zekering, polen, curve). Wat verborgen is, staat ook niet in de lijst met kringen.
- **Bord zonder eigen automaat of differentieel**: de voeding loopt onder de rail zoals bij een gewoon bord; de kringen beginnen links in plaats van na de hele voedingslijn.
- **Lange kringnaam** staat altijd volledig op het schema (vroeger viel het einde stil weg).
- De kringnaam staat niet meer over de **h** of de tekst van het bovenste punt.
- Een **lange tekst boven een symbool** die over het symbool ervoor zou lopen, begint nu bij zijn eigen symbool en loopt naar rechts; de kring wordt indien nodig iets breder. Korte teksten blijven gecentreerd.
- Symbolen volgens de gebruikelijke Belgische tekening: drukknop met dimmer, dimmer (relais), bewegingsdetector gericht, parlofoon, noodverlichting decentraal, veiligheidstransformator, verbreekcontact, camera (dome, in behuizing, beweegbaar), geluidsbron autonoom, overspannings- en bliksembeveiliging, trillingsdetector mechanisch, TL met centrale noodverlichting.
- Nieuwe keuzes: stopcontact met **twee fasen** en nul, **relais algemeen** (leeg kader), **differentieel op een leiding**, kortsluitvermogen in een kadertje bij een automaat op een leiding.
- Bij *Toestel* staan Boiler, Elektrische verwarming en Warmtepomp niet meer in de lijst: dat zijn eigen symbolen (oude projecten openen zoals vroeger).

**Lijst met kringen**
- Staat er geen differentieel boven een kring en is *Vóór dit bord* onbekend, dan staat er "–" in plaats van een veronderstelde "Δ300mA type A".

**Project en titelhoek**
- Netspanning **Monofasig 230 V (1P+N)** erbij (titelhoek "230V + N ~ 50Hz"), ook voor een extra bord.
- Een uitgevinkt **Net** of **Aarding** bij *Tonen op titelhoek* komt nu ook echt niet meer op de afdruk (ook niet in de kop per bord van de lijst met kringen).
- Het **logo uit een geopend project** en oudere projectgegevens zonder invulveld blijven nu bewaard als je de pagina herlaadt of het programma opnieuw start. Voordien verdwenen ze dan, en ontbraken ze bij een volgende keer opslaan.

**Afdruk**
- De **titelhoek** is op elk blad 35% groter en daardoor beter leesbaar.
- Wat aangevinkt is bij *Tonen op titelhoek* en ingevuld is, staat nu ook echt op de afdruk: ondernemingsnr., tel., GSM en e-mail van de klant, de contactpersoon van de installateur, het controleorganisme (eigen vak) en het aardingsstelsel.
- Heb je de bladen van het eendraadschema **zelf verdeeld**, dan wordt het schema zo groot als het drukste blad toelaat (tot 1,4 keer de gewone grootte); alle bladen blijven even groot. Minder kringen per blad = groter schema.

**Situatieplan**
- Een **foto of PDF** op het tekenvlak slepen voegt ze toe als achtergrond. Een **projectbestand** (.vsx of .json) op het programma slepen opent het (met dezelfde vraag als het huidige project nog niet opgeslagen is). Een ander bestand geeft een melding.
- Bij het **openen** van een project wordt niets meer verschoven: trappen en symbolen blijven waar ze in het bestand staan. Tegen de muur kleven gebeurt alleen nog bij tekenen en verslepen.
- **Zuiniger met geheugen** bij achtergrondfoto's: ongedaan maken houdt elke foto maar één keer bij, tekenen en zoomen gaan vlotter, het afdrukvoorbeeld wordt vrijgegeven als je Afdrukken verlaat en PDF maken gebruikt minder geheugen per bladzijde. Opslaan, afdruk en PDF bevatten de foto zoals vroeger.
- **Voorraad**: een symbool met meerdere exemplaren (bv. ×6) blijft gekozen tot ze allemaal liggen; de tegel telt af. Lange namen blijven binnen hun tegel (volledige naam als tip).
- **Volgorde van de verdiepingen**: sleep een tab met de muis (op een tablet: eerst even ingedrukt houden), of gebruik *Naar links* / *Naar rechts* bij *Instellingen*. De afdruk volgt die volgorde.
- Een symbool dat je **zelf draait** (ook al tijdens het plaatsen), houdt die stand tegen een muur, ook als je het naar een andere muur sleept. Symbolen die je nooit draaide, volgen de muur zoals vroeger.
- Oude meldingen verdwijnen na Esc, Ongedaan, Opnieuw of een ander tabblad (ook in het eendraadschema).

**Document**
- Het voorbeeld van de titelhoek is nu de echte titelhoek, groot bovenaan; klik erop om te vergroten, in te zoomen (+/−, muiswiel, twee vingers) en te verschuiven.
- Nieuw project: de polen van de hoofddifferentieel en het aantal aders van de voedingskabel volgen het gekozen net en aardingsstelsel, zolang je ze zelf nog niet veranderd hebt. Wat je zelf op het schema aanpast, wordt nooit overschreven. Het net heet nu "Driefasig 3×400 V + N".
- Wat je zelf typt (omschrijvingen, namen van borden en verdiepingen, teksten) wordt nooit vertaald: in het Frans of Engels komt het op de afdruk zoals je het typte.
- Titelhoek: "Verdeelbord:" in plaats van "Naam verdeelbord:".

**Veiligheid**
- Een **PDF als achtergrond** wordt ingelezen in een apart onderdeel van de browser, zodat het scherm bruikbaar blijft. Een kwaadaardige PDF die het programma liet vastlopen (een klein bestand dat uitgepakt gigabytes bevat, of een afbeelding met valse afmetingen), geeft nu de melding dat de PDF te zwaar is.
- Een **foto met onmogelijke afmetingen** (bv. een bestand dat beweert 65 535 × 65 535 pixels groot te zijn) wordt geweigerd met een melding, in plaats van "Foto inladen…" te laten staan. Een scan van een A0-plan op 300 dpi blijft gewoon mogelijk.
- Een **beschadigd projectbestand** wordt bij het openen geweigerd met een melding; het project dat openstaat, blijft ongewijzigd. Ook een beschadigde toestand in de browser laat het programma niet meer vastlopen: het start gewoon en zet die toestand opzij.
- Onzichtbare **stuurtekens** worden uit teksten en bestandsnamen gehaald, zodat het maken van een PDF altijd lukt.
- Programma voor Windows en Mac: het venster toont nog strikter enkel het programma zelf.
- Op GitHub wordt het programma gebouwd zonder schrijfrechten; een aparte stap zet het bij Releases.
- Onderdeel `cookie` van het programma voor Windows en Mac bijgewerkt naar 0.18.3 (GitHub-waarschuwing; VoltSchematix gebruikt geen cookies en was niet getroffen).
- Het installatieprogramma voor Windows downloadt niets meer tijdens de installatie en is niet meer gecomprimeerd, zodat virusscanners het minder vaak ten onrechte als verdacht aanduiden. Het programma gebruikt WebView2 van Microsoft; dat zit in Windows 11 en in een bijgewerkte Windows 10. Start het niet, installeer dan de WebView2 Runtime van Microsoft.

Bestaande projecten openen zonder aanpassing. Wat er anders uitziet: de vernieuwde symbolen, lange teksten boven een symbool, lange kringnamen en een bord zonder eigen beveiliging. Een vermogenschakelaar verschijnt in een oudere versie als gewone automaat.

### Français

**Schéma unifilaire**
- **Disjoncteur de puissance** comme nouveau type de protection : protection principale d'un tableau, dans l'alimentation, sous *En amont de ce tableau* et sur un circuit. On change de type avec les mêmes boutons qu'entre disjoncteur, différentiel et disjoncteur différentiel. Données : pôles, courant nominal (aussi au-delà de 63 A), courant réglable Ir et pouvoir de coupure, chacun avec un œil. Dessin : interrupteur avec un petit carré sur le couteau, texte p. ex. « 4P - 250A Ir 200A 25kA ».
- **Pouvoir de coupure** aussi pour un différentiel et pour un disjoncteur dans l'alimentation d'un tableau (petit cadre, comme pour les circuits). Masqué par défaut ; activez l'œil pour l'afficher.
- **Courbe d'un différentiel** (p. ex. « 4P - B 40A »), avec un œil, masquée par défaut.
- **En amont de ce tableau** : chaque donnée a maintenant un œil (type, sensibilité, calibre, pôles, courbe). Ce qui est masqué n'apparaît pas non plus dans la liste des circuits.
- **Tableau sans disjoncteur ni différentiel propre** : l'alimentation passe sous le rail comme pour un tableau ordinaire ; les circuits commencent à gauche au lieu d'après toute la ligne d'alimentation.
- Un **nom de circuit long** est toujours affiché en entier (avant, la fin disparaissait sans avertissement).
- Le nom du circuit ne recouvre plus le **h** ni le texte du point supérieur.
- Un **texte long au-dessus d'un symbole** qui chevaucherait le symbole précédent commence désormais à son propre symbole et va vers la droite ; le circuit s'élargit un peu si nécessaire. Les textes courts restent centrés.
- Symboles selon le dessin belge habituel : bouton-poussoir avec variateur, variateur (relais), détecteur de mouvement dirigé, parlophone, éclairage de secours décentralisé, transformateur de sécurité, contact à ouverture, caméra (dôme, sous boîtier, orientable), source sonore autonome, protection contre les surtensions et la foudre, détecteur de vibrations mécanique, TL avec éclairage de secours centralisé.
- Nouveaux choix : prise avec **deux phases** et neutre, **relais général** (cadre vide), **différentiel sur un câble**, pouvoir de coupure dans un cadre pour un disjoncteur sur câble.
- Sous *Appareil*, Boiler, Chauffage électrique et Pompe à chaleur ne sont plus dans la liste : ce sont des symboles à part (les anciens projets s'ouvrent comme avant).

**Liste des circuits**
- S'il n'y a pas de différentiel au-dessus d'un circuit et que *En amont de ce tableau* est inconnu, la liste affiche « – » au lieu d'un « Δ300mA type A » supposé.

**Projet et cartouche**
- Tension **Monophasé 230 V (1P+N)** ajoutée (cartouche « 230V + N ~ 50Hz »), aussi pour un tableau supplémentaire.
- **Réseau** ou **Mise à la terre** décoché sous *Afficher dans le cartouche* n'est réellement plus imprimé (ni dans l'en-tête par tableau de la liste des circuits).
- Le **logo d'un projet ouvert** et les anciennes données de projet sans champ sont maintenant conservés lorsque vous rechargez la page ou redémarrez le programme. Auparavant, ils disparaissaient et manquaient lors de l'enregistrement suivant.

**Impression**
- Le **cartouche** est 35 % plus grand sur chaque page, donc plus lisible.
- Ce qui est coché sous *Afficher dans le cartouche* et rempli est maintenant réellement imprimé : n° d'entreprise, tél., GSM et e-mail du client, personne de contact de l'installateur, organisme de contrôle (case propre) et schéma de mise à la terre.
- Si vous avez **réparti vous-même** les pages du schéma unifilaire, le schéma devient aussi grand que le permet la page la plus chargée (jusqu'à 1,4 fois la taille normale) ; toutes les pages gardent la même taille. Moins de circuits par page = schéma plus grand.

**Plan de situation**
- Glisser une **photo ou un PDF** sur la zone de dessin l'ajoute comme arrière-plan. Glisser un **fichier de projet** (.vsx ou .json) sur le programme l'ouvre (avec la même question si le projet actuel n'est pas enregistré). Un autre fichier affiche un message.
- À l'**ouverture** d'un projet, plus rien n'est déplacé : escaliers et symboles restent où ils sont dans le fichier. L'accrochage au mur se fait uniquement en dessinant et en déplaçant.
- **Moins de mémoire** avec des photos de fond : l'annulation ne garde chaque photo qu'une seule fois, dessiner et zoomer est plus fluide, l'aperçu avant impression est libéré quand vous quittez Imprimer et la création du PDF utilise moins de mémoire par page. L'enregistrement, l'impression et le PDF contiennent la photo comme avant.
- **Stock** : un symbole en plusieurs exemplaires (p. ex. ×6) reste sélectionné jusqu'à ce qu'ils soient tous placés ; la vignette décompte. Les noms longs restent dans leur vignette (nom complet en info-bulle).
- **Ordre des étages** : faites glisser un onglet avec la souris (sur tablette : maintenez d'abord le doigt), ou utilisez *Vers la gauche* / *Vers la droite* dans *Paramètres*. L'impression suit cet ordre.
- Un symbole que vous **pivotez vous-même** (aussi pendant le placement) garde son orientation contre un mur, même si vous le glissez vers un autre mur. Les symboles jamais pivotés suivent le mur comme avant.
- Les anciens messages disparaissent après Échap, Annuler, Rétablir ou un changement d'onglet (aussi dans le schéma unifilaire).

**Document**
- L'aperçu du cartouche est maintenant le vrai cartouche, en grand en haut ; cliquez dessus pour l'agrandir, zoomer (+/−, molette, deux doigts) et le déplacer.
- Nouveau projet : les pôles du différentiel principal et le nombre de conducteurs du câble d'alimentation suivent le réseau et le schéma de liaison à la terre choisis, tant que vous ne les avez pas modifiés vous-même. Ce que vous modifiez sur le schéma n'est jamais écrasé. Le réseau triphasé s'affiche « 3×400 V + N ».
- Ce que vous tapez vous-même (descriptions, noms de tableaux et d'étages, textes) n'est jamais traduit : il est imprimé tel que vous l'avez tapé.
- Cartouche : « Tableau : » au lieu de « Nom du tableau : ».

**Sécurité**
- Un **PDF en arrière-plan** est importé dans une partie séparée du navigateur, de sorte que l'écran reste utilisable. Un PDF malveillant qui bloquait le programme (un petit fichier contenant des gigaoctets une fois décompressé, ou une image aux dimensions falsifiées) affiche maintenant le message que le PDF est trop lourd.
- Une **photo aux dimensions impossibles** (p. ex. un fichier qui prétend faire 65 535 × 65 535 pixels) est refusée avec un message, au lieu de laisser « Chargement de la photo… » affiché. Un scan d'un plan A0 à 300 dpi reste possible.
- Un **fichier de projet endommagé** est refusé à l'ouverture avec un message ; le projet ouvert reste inchangé. Un état endommagé dans le navigateur ne bloque plus le programme non plus : il démarre normalement et met cet état de côté.
- Les **caractères de contrôle** invisibles sont retirés des textes et des noms de fichiers, de sorte que la création d'un PDF réussit toujours.
- Programme pour Windows et Mac : la fenêtre n'affiche, de façon encore plus stricte, que le programme lui-même.
- Sur GitHub, le programme est construit sans droits d'écriture ; une étape séparée le place dans Releases.
- Composant `cookie` du programme pour Windows et Mac mis à jour vers 0.18.3 (avertissement GitHub ; VoltSchematix n'utilise pas de cookies et n'était pas concerné).
- Le programme d'installation pour Windows ne télécharge plus rien pendant l'installation et n'est plus compressé, afin que les antivirus le signalent moins souvent à tort comme suspect. Le programme utilise WebView2 de Microsoft, présent dans Windows 11 et dans un Windows 10 à jour. S'il ne démarre pas, installez le WebView2 Runtime de Microsoft.

Les projets existants s'ouvrent sans adaptation. Ce qui change d'aspect : les symboles renouvelés, les textes longs au-dessus d'un symbole, les noms de circuit longs et un tableau sans protection propre. Un disjoncteur de puissance apparaît comme disjoncteur ordinaire dans une version plus ancienne.

### English

**Single-line diagram**
- **Power circuit breaker** as a new kind of protection: as main protection of a board, in the supply, under *Upstream of this board* and on a circuit. Switch with the same buttons as between circuit breaker, RCD and RCBO. Data: poles, rated current (also above 63 A), adjustable current Ir and breaking capacity, each with an eye. Drawing: switch with a small square on the blade, text e.g. "4P - 250A Ir 200A 25kA".
- **Short-circuit capacity** also for an RCD and for a circuit breaker in the supply of a board (small box, as for circuits). Hidden by default; switch the eye on to show it.
- **Curve of an RCD** (e.g. "4P - B 40A"), with an eye, hidden by default.
- **Upstream of this board**: every value now has an eye (type, sensitivity, rating, poles, curve). What is hidden is also left out of the list of circuits.
- **Board without its own breaker or RCD**: the supply runs under the rail like for an ordinary board; circuits start on the left instead of after the whole supply line.
- A **long circuit name** is always shown in full (before, the end was silently dropped).
- The circuit name no longer covers the **h** or the text of the top point.
- A **long text above a symbol** that would run over the previous symbol now starts at its own symbol and runs to the right; the circuit gets slightly wider if needed. Short texts stay centred.
- Symbols according to the usual Belgian drawing: push button with dimmer, dimmer (relay), directional motion detector, door phone, decentralised emergency lighting, safety transformer, break contact, camera (dome, in housing, movable), autonomous sound source, surge and lightning protection, mechanical vibration detector, fluorescent light with central emergency lighting.
- New choices: socket with **two phases** and neutral, **general relay** (empty frame), **RCD on a cable**, short-circuit capacity in a box for a circuit breaker on a cable.
- Under *Appliance*, Water heater, Electric heating and Heat pump are no longer in the list: they are symbols of their own (old projects open as before).

**List of circuits**
- If there is no RCD above a circuit and *Upstream of this board* is unknown, the list shows "–" instead of an assumed "Δ300mA type A".

**Project and title block**
- Supply **Single-phase 230 V (1P+N)** added (title block "230V + N ~ 50Hz"), also for an extra board.
- **Network** or **Earthing** unticked under *Show in title block* is now really left off the print (also in the per-board heading of the list of circuits).
- The **logo from an opened project** and older project data without a field are now kept when you reload the page or restart the program. Previously they disappeared and were missing the next time you saved.

**Printing**
- The **title block** is 35% larger on every page, so it is easier to read.
- What is ticked under *Show in title block* and filled in is now really printed: company number, phone, mobile and e-mail of the client, the installer's contact person, the inspection body (own box) and the earthing system.
- If you **split the pages** of the single-line diagram yourself, the diagram becomes as large as the busiest page allows (up to 1.4 times the normal size); all pages keep the same size. Fewer circuits per page = larger diagram.

**Site plan**
- Dragging a **photo or PDF** onto the drawing area adds it as background. Dragging a **project file** (.vsx or .json) onto the program opens it (with the same question if the current project is not saved). Any other file shows a message.
- **Opening** a project no longer moves anything: stairs and symbols stay where they are in the file. Sticking to walls only happens while drawing and dragging.
- **Less memory** with background photos: undo keeps each photo only once, drawing and zooming are smoother, the print preview is released when you leave Print, and making a PDF uses less memory per page. Saving, printing and the PDF contain the photo as before.
- **Inventory**: a symbol with several copies (e.g. ×6) stays selected until they are all placed; the tile counts down. Long names stay inside their tile (full name as a tooltip).
- **Order of the floors**: drag a tab with the mouse (on a tablet: press and hold first), or use *Move left* / *Move right* under *Settings*. The printout follows that order.
- A symbol you **rotate yourself** (also while placing it) keeps that orientation against a wall, also when you drag it to another wall. Symbols you never rotated follow the wall as before.
- Old messages disappear after Esc, Undo, Redo or switching tabs (also in the single-line diagram).

**Document**
- The title block preview is now the real title block, large at the top; click it to enlarge, zoom in (+/−, mouse wheel, two fingers) and pan.
- New project: the poles of the main RCD and the number of cores of the supply cable follow the chosen network and earthing system, as long as you have not changed them yourself. What you change on the diagram is never overwritten. The three-phase network is shown as "3×400 V + N".
- What you type yourself (descriptions, names of boards and floors, texts) is never translated: in French or English it is printed exactly as you typed it.
- Title block: "Board:" instead of "Board name:".

**Security**
- A **PDF as background** is read in a separate part of the browser, so the screen stays usable. A malicious PDF that made the program hang (a small file that unpacks to gigabytes, or an image with fake dimensions) now shows the message that the PDF is too heavy.
- A **photo with impossible dimensions** (e.g. a file that claims to be 65,535 × 65,535 pixels) is refused with a message, instead of leaving "Loading photo…" on screen. A scan of an A0 plan at 300 dpi still works.
- A **damaged project file** is refused when opening, with a message; the project that is open stays unchanged. A damaged state in the browser no longer makes the program hang either: it starts normally and sets that state aside.
- Invisible **control characters** are removed from texts and file names, so making a PDF always works.
- Program for Windows and Mac: the window shows, even more strictly, only the program itself.
- On GitHub the program is built without write permissions; a separate step puts it on Releases.
- Component `cookie` of the program for Windows and Mac updated to 0.18.3 (GitHub alert; VoltSchematix uses no cookies and was not affected).
- The Windows installer no longer downloads anything during installation and is no longer compressed, so antivirus programs flag it as suspicious less often by mistake. The program uses Microsoft WebView2, included in Windows 11 and in an up-to-date Windows 10. If it does not start, install the Microsoft WebView2 Runtime.

Existing projects open without changes. What looks different: the renewed symbols, long texts above a symbol, long circuit names and a board without its own protection. A power circuit breaker shows as an ordinary circuit breaker in an older version.

## 1.0.10

### Nederlands

**Situatieplan**
- **Doorkijk** (enkel in het programma voor Windows): het tekenvlak wordt doorzichtig, zodat je een PDF of foto die achter het venster openstaat kunt overtrekken zonder ze in te laden. Met *Venster bovenaan houden* en *Beeld vastzetten*. Doorkijk komt niet in het project en niet op de afdruk.
- **Veel achtergrondfoto's**: met een tiental foto's of scans raakte de opslag van de browser vol. Het lopende werk werd dan niet meer automatisch bewaard, en wat je daarna tekende ging verloren bij herladen. Foto's worden nu apart bewaard, zodat dat niet meer gebeurt. Lukt automatisch bewaren toch niet, dan staat er een blijvende waarschuwing met de knop *Opslaan*.
- **Foto op maat zetten**: de werkelijke afstand, de breedte, de hoogte en de hoek aanvaarden nu altijd een komma of een punt. In een browser in een andere taal viel de komma weg (8,00 werd 800). Een afstand die de foto onwaarschijnlijk groot of klein maakt, wordt geweigerd met uitleg.
- *Foto op maat zetten* vanuit de knop **Achtergrond**: na de twee punten verschijnt het vak voor de afstand nu altijd.

**Update beschikbaar**
- **Windows en Mac**: het venster achter het versienummer toonde nog de oude tekst, zonder het vinkje om de updatecontrole aan of uit te zetten. Dat is hersteld.
- Na **Ja** op de vraag zie je meteen het resultaat. In het venster achter het versienummer staat wanneer er laatst gecontroleerd is, met een knop **Nu controleren**.

Bestaande projecten openen zonder aanpassing en zien er hetzelfde uit.

### Français

**Plan de situation**
- **Transparence** (uniquement dans le programme pour Windows) : la zone de dessin devient transparente, pour retracer un PDF ou une photo ouverte derrière la fenêtre sans l'importer. Avec *Garder la fenêtre au premier plan* et *Verrouiller la vue*. La transparence n'est ni enregistrée dans le projet ni imprimée.
- **Nombreuses photos de fond** : avec une dizaine de photos ou de scans, le stockage du navigateur était plein. Le travail en cours n'était alors plus enregistré automatiquement, et ce que vous dessiniez ensuite était perdu au rechargement. Les photos sont désormais conservées à part. Si l'enregistrement automatique échoue malgré tout, un avertissement permanent s'affiche avec le bouton *Enregistrer*.
- **Mettre la photo à l'échelle** : la distance réelle, la largeur, la hauteur et l'angle acceptent toujours une virgule ou un point. Dans un navigateur dans une autre langue, la virgule disparaissait (8,00 devenait 800). Une distance qui rendrait la photo invraisemblablement grande ou petite est refusée avec une explication.
- *Mettre la photo à l'échelle* depuis le bouton **Arrière-plan** : après les deux points, le champ de la distance apparaît désormais toujours.

**Mise à jour disponible**
- **Windows et Mac** : la fenêtre derrière le numéro de version affichait encore l'ancien texte, sans la case pour activer ou désactiver la vérification. C'est corrigé.
- Après **Oui** à la question, vous voyez tout de suite le résultat. La fenêtre derrière le numéro de version indique la dernière vérification, avec un bouton **Vérifier maintenant**.

Les projets existants s'ouvrent sans adaptation et ont le même aspect.

### English

**Site plan**
- **See-through** (only in the program for Windows): the drawing area becomes transparent, so you can trace a PDF or photo that is open behind the window without importing it. With *Keep the window on top* and *Lock the view*. See-through is not stored in the project and is not printed.
- **Many background photos**: with about ten photos or scans the browser's storage filled up. Work in progress was then no longer saved automatically, and what you drew afterwards was lost on reload. Photos are now kept separately so this no longer happens. If automatic saving still fails, a lasting warning appears with a *Save* button.
- **Scale photo**: the real distance, width, height and angle now always accept a comma or a point. In a browser set to another language the comma was dropped (8,00 became 800). A distance that would make the photo implausibly large or small is refused with an explanation.
- *Scale photo* from the **Background** button: after the two points the distance field now always appears.

**Update available**
- **Windows and Mac**: the window behind the version number still showed the old text, without the checkbox to switch the update check on or off. This is fixed.
- After **Yes** to the question you immediately see the result. The window behind the version number shows the last check, with a **Check now** button.

Existing projects open without changes and look the same.

## 1.0.9

### Nederlands

**Eendraadschema**
- **Kiezen of typen in één vak**: kabeltype, kabel (bv. 5G4), kabel van de voeding, zekering en kortsluitvermogen. Klikken toont altijd de volledige lijst; je mag ook zelf een waarde typen (bv. een eigen kabeltype, 125 A of 15000 A). Het aparte vak *Ander type…* is weg.
- Kabeltype **Flex** erbij.
- Knop **Selecteren** in de bovenste balk (stopt met plaatsen of verplaatsen, zoals Esc). De knoppen staan nu in dezelfde volgorde als op het situatieplan.
- **Signalisatielampje** bij een dubbele wisselschakelaar wordt getekend.
- Eigenschappen die bij de gekozen soort niets doen, staan er niet meer (bv. *Aantal buislampen* enkel bij een TL-armatuur, *Nulgeleider* enkel bij drie fasen).
- De knoppen *Vóór dit bord* worden niet meer afgekapt; de uitleg bij *Naam van het bord* staat op de juiste plaats.

**Situatieplan**
- Een symbool dat je op het eendraadschema **verwijdert**, verdwijnt nu ook van het situatieplan (geen rood vraagteken meer). Hetzelfde als je het aantal verlaagt of *Niet op het situatieplan* aanvinkt. *Ongedaan maken* zet het terug op dezelfde plaats. Verwijderen op het situatieplan laat het eendraadschema ongemoeid.
- **Trappen**: de looplijn (lijn, bolletje en pijl) is weg; enkel de treden blijven.
- Een **aansluitpunt** uit het eendraadschema wordt getekend zoals het losse symbool, met een beentje.
- *Achtergrondfoto* en *Foto op maat zetten* staan enkel nog onder de knop **Achtergrond**.

**Afdrukken en document**
- Bladen met dezelfde naam krijgen een volgnummer in de keuzelijst, bv. *Lijst met kringen (1/2)*.
- De keuzes onder *Eendraadschema* en *Lijst met kringen* staan netjes onder elkaar.
- Controleorganisme: kiezen of typen in één vak.

**Uiterlijk**
- Het **lichte thema** is minder fel: middengrijs met antraciet, met meer contrast. Het donkere thema is ongewijzigd.

**Update beschikbaar**
- Het HTML-bestand op je computer en de programma's voor Windows en Mac vragen bij de eerste start of ze **online mogen controleren of er een update beschikbaar is**. Zeg je ja, dan wordt hoogstens één keer per dag enkel een versienummer opgehaald; over jou of je projecten wordt niets verstuurd. Is er een nieuwe versie, dan staat dat bovenaan met de knop *Downloaden*. Er wordt niets vanzelf gedownload of geïnstalleerd. Aan- of uitzetten: klik op het versienummer.

**Herstellingen**
- Een leeg project gold soms als gewijzigd na het openen van *Afdrukken*.

Bestaande projecten openen zonder aanpassing en zien er hetzelfde uit, behalve de trappen (zonder looplijn) en het aansluitpunt (met beentje) op het situatieplan. Projecten blijven uitwisselbaar tussen Windows, Mac, de online versie en het HTML-bestand.

### Français

**Schéma unifilaire**
- **Choisir ou taper dans un seul champ** : type de câble, câble (p. ex. 5G4), câble d'alimentation, protection (A) et pouvoir de coupure. Un clic affiche toujours la liste complète ; vous pouvez aussi taper votre propre valeur (p. ex. un autre type de câble, 125 A ou 15000 A). Le champ séparé *Autre type…* a disparu.
- Type de câble **Flex** ajouté.
- Bouton **Sélectionner** dans la barre du haut (arrête le placement ou le déplacement, comme Esc). Les boutons sont dans le même ordre que sur le plan de situation.
- La **lampe de signalisation** d'un double va-et-vient est dessinée.
- Les propriétés sans effet pour le type choisi ne sont plus affichées (p. ex. *Nombre de tubes* uniquement pour une armature TL, *Conducteur neutre* uniquement en triphasé).
- Les boutons *En amont de ce tableau* ne sont plus coupés ; l'explication du *Nom du tableau* est au bon endroit.

**Plan de situation**
- Un symbole **supprimé** sur le schéma unifilaire disparaît aussi du plan de situation (plus de point d'interrogation rouge). De même si vous diminuez le nombre ou cochez *Pas sur le plan de situation*. *Annuler* le remet au même endroit. Supprimer sur le plan ne touche pas au schéma unifilaire.
- **Escaliers** : la ligne de foulée (ligne, point et flèche) a disparu ; seules les marches restent.
- Un **point de raccordement** du schéma unifilaire est dessiné comme le symbole libre, avec une patte.
- *Photo de fond* et *Mettre la photo à l'échelle* se trouvent uniquement sous le bouton **Arrière-plan**.

**Impression et document**
- Les feuilles de même nom reçoivent un numéro dans la liste, p. ex. *Liste des circuits (1/2)*.
- Les choix sous *Schéma unifilaire* et *Liste des circuits* sont alignés l'un sous l'autre.
- Organisme de contrôle : choisir ou taper dans un seul champ.

**Apparence**
- Le **thème clair** est moins vif : gris moyen et anthracite, avec plus de contraste. Le thème sombre est inchangé.

**Mise à jour disponible**
- Le fichier HTML sur votre ordinateur et les programmes pour Windows et Mac demandent au premier démarrage s'ils peuvent **vérifier en ligne si une mise à jour est disponible**. Si vous acceptez, seul un numéro de version est récupéré, au maximum une fois par jour ; rien n'est envoyé à votre sujet ou au sujet de vos projets. S'il existe une nouvelle version, elle est signalée en haut avec le bouton *Télécharger*. Rien n'est téléchargé ou installé automatiquement. Activer ou désactiver : cliquez sur le numéro de version.

**Corrections**
- Un projet vide était parfois considéré comme modifié après l'ouverture d'*Imprimer*.

Les projets existants s'ouvrent sans adaptation et ont le même aspect, sauf les escaliers (sans ligne de foulée) et le point de raccordement (avec patte) sur le plan de situation. Les projets restent échangeables entre Windows, Mac, la version en ligne et le fichier HTML.

### English

**Single-line diagram**
- **Pick or type in one field**: cable type, cable (e.g. 5G4), supply cable, breaker rating and breaking capacity. A click always shows the full list; you can also type your own value (e.g. another cable type, 125 A or 15000 A). The separate *Other type…* field is gone.
- Cable type **Flex** added.
- **Select** button in the top bar (stops placing or moving, like Esc). The buttons are now in the same order as on the site plan.
- The **signal lamp** of a double two-way switch is drawn.
- Properties that do nothing for the chosen kind are no longer shown (e.g. *Number of tubes* only for a fluorescent fitting, *Neutral conductor* only with three phases).
- The *Upstream of this board* buttons are no longer cut off; the explanation for *Board name* is in the right place.

**Site plan**
- A symbol you **delete** on the single-line diagram now also disappears from the site plan (no more red question mark). The same when you lower the number or tick *Not on the site plan*. *Undo* puts it back in the same place. Deleting on the site plan leaves the single-line diagram untouched.
- **Stairs**: the walking line (line, dot and arrow) is gone; only the steps remain.
- A **connection point** from the single-line diagram is drawn like the loose symbol, with a short leg.
- *Background photo* and *Scale photo* are now only under the **Background** button.

**Printing and document**
- Sheets with the same name get a number in the list, e.g. *List of circuits (1/2)*.
- The choices under *Single-line diagram* and *List of circuits* are neatly stacked.
- Inspection body: pick or type in one field.

**Appearance**
- The **light theme** is less bright: mid-grey with anthracite, with more contrast. The dark theme is unchanged.

**Update available**
- The HTML file on your computer and the programs for Windows and Mac ask at first start whether they may **check online whether an update is available**. If you say yes, only a version number is fetched, at most once a day; nothing about you or your projects is sent. If there is a new version, it is shown at the top with the *Download* button. Nothing is downloaded or installed automatically. To switch it on or off: click the version number.

**Fixes**
- An empty project was sometimes considered changed after opening *Print*.

Existing projects open without changes and look the same, except stairs (no walking line) and the connection point (with a leg) on the site plan. Projects remain interchangeable between Windows, Mac, the online version and the HTML file.

## 1.0.8

### Nederlands

**Eendraadschema**
- Eenvoudiger werken: zonder selectie zie je de symbolen, met een selectie de eigenschappen (met **← Symbolen** om terug te gaan). Het tandwiel *Algemeen* is weg.
- **Kopiëren** (Ctrl+C / Ctrl+V) van een kring, differentieel of automaat met alles erachter, een punt of een symbool; meteen meerdere keren plaatsen. Tabblad **Gekopieerd** met je laatste kopieën.
- **Favorieten**: ook een hele kring als favoriet bewaren.
- **Automaat, differentieel of differentieelautomaat**: met één klik omzetten in de eigenschappen, ook de hoofdbeveiliging. Een kring achter een differentieel zonder rail kan.
- **Verplaatsen** van een differentieel of automaat met rail, met alles erachter.
- **Toestellen tussen beveiliging en rail** (UPS, omvormer-lader …) via het palet, ook meerdere boven elkaar.
- **Vóór dit bord**: automaat, differentieel of differentieelautomaat die vóór het bord staat, met waarden, plaats en tonen op het schema.
- **Overspanningsbeveiliging** in serie of parallel naar de aarde.
- **Meerdere verdeelborden**: net en aardingsstelsel per bord.
- **Losse tekst**: typen rechtstreeks op het schema; Enter begint een nieuwe regel, ernaast klikken of Esc = klaar.
- **Passend** zoomt op je schema; de tabbladen van het palet passen ook op een laptopscherm.

**Situatieplan**
- **Losse tekst** in de bovenste balk, zoals op het eendraadschema: meteen typen op het plan, meerdere regels, kleur, grootte en richting (horizontaal/verticaal).
- **Losse symbolen** (UTP/FTP, aftakkast, drukknop, branddetector, bewegingsdetector …) met eigen tekst.
- Alles van het eendraadschema kan op het plan, behalve beveiligingen en leidingen; vinkje *Niet op het situatieplan* per symbool.
- Een klik plaatst zolang een symbool gekozen is; Esc of Selecteren stopt.
- Schaal **1:60** erbij; *Automatisch* kiest de grootste standaardschaal die past.
- Symbolen springen niet meer ver naar een muur of naar andere punten (hoogstens 10 cm).
- Grootte van de symbolen per verdieping, deur met 4 draairichtingen of enkel een deurgat, Foto op maat zetten.
- Veel sneller bij grote plannen.

**Document, afdrukken en opslaan**
- Meerdere verdeelborden overzichtelijk, elk in een eigen kader.
- Titelhoek: lange namen worden niet meer afgekapt.
- Afdrukken: de bladkiezer toont wat op elk blad staat.
- **Reservekopieën** (knop op Document): terugzetten per project; kopieën ouder dan 3 maanden verdwijnen vanzelf. Je eigen projectbestanden worden nooit gewist.
- De vraag *niet opgeslagen* komt enkel nog als er echt iets veranderd is.

**Weggelaten**
- Materiaallijst en Excel-export, tabblad *Mijn projecten*, knop *Voorbeeld invullen* en de automatische controles. Oude bestanden met een materiaallijst openen gewoon; die gegevens blijven ongewijzigd in het bestand.

**Veiligheid en herstellingen**
- PDF.js 6.2.108 (achtergrondfoto uit een PDF), veiligheidslek CVE-2024-4367 opgelost; alles werkt zonder internet.
- Herstellingen uit 1.0.7: veld *Net* in het Frans en Engels, afdrukinstellingen van een ouder bestand, afdrukvoorbeeld dat soms niet bijwerkte, werkmodus in het Frans en Engels, Ongedaan maken na het wijzigen van een losse tekst.
- Symbolen netjes getekend bij combinaties: drukknop en schakelaar met rolluik, dimmer of trek (ook samen), contactdoos met 3 fasen en transformator of schakelaar, verdeelbordkader dat meegroeit, schakelaar/sensor/wandmontage bij TL, spot, LED en signalisatielamp, verwarmen/koelen bij de ketel, tekentjes bij domotica.

Projecten blijven uitwisselbaar tussen Windows, Mac, de online versie en het HTML-bestand. Projecten van 1.0.7 openen zonder aanpassing.

### Français

**Schéma unifilaire**
- Plus simple : sans sélection, vous voyez les symboles ; avec une sélection, les propriétés (avec **← Symboles** pour revenir). La roue dentée *Général* a disparu.
- **Copier** (Ctrl+C / Ctrl+V) un circuit, un différentiel ou un disjoncteur avec tout ce qui suit, un point ou un symbole ; le placer plusieurs fois de suite. Onglet **Copié** avec vos dernières copies.
- **Favoris** : enregistrer aussi un circuit entier.
- **Disjoncteur, différentiel ou disjoncteur différentiel** : conversion en un clic dans les propriétés, aussi pour la protection principale. Un circuit derrière un différentiel sans rail est possible.
- **Déplacer** un différentiel ou un disjoncteur avec rail, avec tout ce qui suit.
- **Appareils entre protection et rail** (onduleur, onduleur-chargeur …) via la palette, aussi plusieurs l'un au-dessus de l'autre.
- **En amont de ce tableau** : disjoncteur, différentiel ou disjoncteur différentiel en amont du tableau, avec valeurs, emplacement et affichage sur le schéma.
- **Protection contre les surtensions** en série ou en parallèle vers la terre.
- **Plusieurs tableaux** : réseau et schéma de liaison à la terre par tableau.
- **Texte libre** : tapez directement sur le schéma ; Enter commence une nouvelle ligne, cliquez à côté ou Esc pour terminer.
- **Ajuster** zoome sur votre schéma ; les onglets de la palette tiennent aussi sur un écran de portable.

**Plan de situation**
- **Texte libre** dans la barre du haut, comme dans le schéma unifilaire : tapez directement sur le plan, plusieurs lignes, couleur, taille et orientation (horizontale/verticale).
- **Symboles libres** (UTP/FTP, boîte de dérivation, bouton-poussoir, détecteur d'incendie, détecteur de mouvement …) avec leur propre texte.
- Tout le schéma unifilaire peut aller sur le plan, sauf les protections et les canalisations ; case *Pas sur le plan de situation* par symbole.
- Un clic place tant qu'un symbole est choisi ; Esc ou Sélectionner arrête.
- Échelle **1:60** en plus ; *Automatique* choisit la plus grande échelle standard qui tient.
- Les symboles ne sautent plus loin vers un mur ou d'autres points (10 cm au maximum).
- Taille des symboles par étage, porte avec 4 sens d'ouverture ou simple baie, *Mettre la photo à l'échelle*.
- Beaucoup plus rapide pour les grands plans.

**Document, impression et enregistrement**
- Plusieurs tableaux clairement présentés, chacun dans son cadre.
- Cartouche : les noms longs ne sont plus coupés.
- Impression : le choix de page indique le contenu de chaque page.
- **Copies de sauvegarde** (bouton dans Document) : restaurer par projet ; les copies de plus de 3 mois disparaissent automatiquement. Vos propres fichiers de projet ne sont jamais effacés.
- La question *non enregistré* n'apparaît plus que si quelque chose a vraiment changé.

**Supprimé**
- Liste de matériel et export Excel, onglet *Mes projets*, bouton *Remplir un exemple* et les contrôles automatiques. Les anciens fichiers avec une liste de matériel s'ouvrent normalement ; ces données restent inchangées dans le fichier.

**Sécurité et corrections**
- PDF.js 6.2.108 (photo de fond depuis un PDF), faille CVE-2024-4367 corrigée ; tout fonctionne sans internet.
- Corrections de la 1.0.7 : champ *Réseau* en français et en anglais, réglages d'impression d'un ancien fichier, aperçu d'impression qui ne se mettait parfois pas à jour, mode travail en français et en anglais, Annuler après la modification d'un texte libre.
- Symboles bien dessinés dans les combinaisons : bouton-poussoir et interrupteur avec volet, variateur ou tirage (aussi ensemble), prise triphasée avec transformateur ou interrupteur, cadre du tableau qui s'agrandit, interrupteur/capteur/montage mural pour TL, spot, LED et lampe de signalisation, chauffage/refroidissement de la chaudière, pictogrammes de la domotique.

Les projets restent échangeables entre Windows, Mac, la version en ligne et le fichier HTML. Les projets de la 1.0.7 s'ouvrent sans modification.

### English

**Single-line diagram**
- Simpler: with nothing selected you see the symbols, with a selection the properties (with **← Symbols** to go back). The *General* gear is gone.
- **Copy** (Ctrl+C / Ctrl+V) a circuit, an RCD or a breaker with everything behind it, a point or a symbol; place it several times in a row. **Copied** tab with your latest copies.
- **Favourites**: save a whole circuit as a favourite too.
- **Circuit breaker, RCD or RCBO**: switch with one click in the properties, also for the main protection. A circuit behind an RCD without a rail is possible.
- **Move** an RCD or a breaker with a rail, with everything behind it.
- **Devices between protection and rail** (UPS, inverter-charger …) from the palette, also several stacked.
- **Upstream of this board**: breaker, RCD or RCBO upstream of the board, with values, location and display on the diagram.
- **Surge protection** in series or in parallel to earth.
- **Several boards**: network and earthing system per board.
- **Free text**: type straight onto the diagram; Enter starts a new line, click next to it or Esc when done.
- **Fit** zooms to your diagram; the palette tabs also fit on a laptop screen.

**Site plan**
- **Free text** in the top bar, as on the single-line diagram: type straight onto the plan, several lines, colour, size and direction (horizontal/vertical).
- **Loose symbols** (UTP/FTP, junction box, push-button, smoke detector, motion detector …) with their own text.
- Everything from the single-line diagram can go on the plan, except protections and cables; *Not on the site plan* tick box per symbol.
- A click places as long as a symbol is chosen; Esc or Select stops.
- Scale **1:60** added; *Automatic* picks the largest standard scale that fits.
- Symbols no longer jump far to a wall or to other points (10 cm at most).
- Symbol size per floor, door with 4 swing directions or just an opening, *Scale photo*.
- Much faster on large plans.

**Document, printing and saving**
- Several boards clearly laid out, each in its own frame.
- Title block: long names are no longer cut off.
- Printing: the page picker shows what is on each page.
- **Backups** (button on Document): restore per project; copies older than 3 months disappear automatically. Your own project files are never deleted.
- The *not saved* question only appears when something has really changed.

**Removed**
- Material list and Excel export, *My projects* tab, *Fill in example* button and the automatic checks. Old files with a material list open normally; that data stays unchanged in the file.

**Security and fixes**
- PDF.js 6.2.108 (background photo from a PDF), security issue CVE-2024-4367 fixed; everything works without internet.
- Fixes from 1.0.7: *Network* field in French and English, print settings of an older file, print preview that sometimes did not update, work mode in French and English, Undo after editing a free text.
- Symbols drawn neatly in combinations: push button and switch with shutter, dimmer or pull cord (also together), three-phase socket with transformer or switch, distribution board frame that grows with the symbol, switch/sensor/wall mounting for fluorescent, spot, LED and signal lamp, heating/cooling on the boiler, home automation icons.

Projects stay interchangeable between Windows, Mac, the online version and the HTML file. Projects from 1.0.7 open without changes.
