# nogergensnaarbinnen

Gratis, zelfstandige interactieve horecakaart. Het project is begonnen in Utrecht en wordt uitgebreid naar alle Nederlandse provincies.

## Vermelding van AI-inhoud

**De locatie-informatie is deels met AI verzameld of verwerkt.** Niet alle bronnen en gegevens zijn onafhankelijk of actueel bevestigd. Controleer openingstijden en toegang rechtstreeks bij de exploitant. Dit is een documentatieverklaring; er wordt geen afzonderlijke AI-waarschuwingsbalk in de huidige kaartinterface getoond.

## Directe websitelinks en bronnen

De actuele aantallen locaties en vastgelegde officiële websites staan in [`data/venues.json`](data/venues.json); die veranderen doorlopend. Wanneer een officiële website ontbreekt, kan de interface een zoeklink tonen, maar die is **geen geverifieerde exploitantenwebsite**. Directe URL's, tijdsbronnen, achtergrondlinks en onderzoeksnotities staan ook in het automatisch afgeleide **[bronnenregister](data/source-register.md)**. Het ingecheckte bronregister kan tot de volgende onderhoudsrun achterlopen op de masterdatabase.

**Bronnenregister automatisch bijgewerkt:** bij elke nieuwe databankpublicatie verzamelt `scripts/build_source_registry.py` alle beschikbare URL's, koppelt ze aan locaties en gebruiksdoel (website, openingstijden, sluitingstijden, laatste toegang, achtergrond), en bewaart de reeds genoteerde controledatums. De [machineleesbare versie](data/source-register.json) heeft bovendien een lijst met ontbrekende websites en onzekere tijden. Curated vindplaatsen voor nieuwe zaken omvatten Centrum Utrecht, Ontdek Utrecht, Uit Utrecht, Uitagenda en De Buik.

**Belangrijk:** het register is geen automatische websitecontrole. Een genoteerde link bewijst niet dat een locatie momenteel open is; bronvelden zonder expliciete controledatum krijgen geen verzonnen datum. Bij de volgende onderzoeksronde moeten de bronnen echt opnieuw worden geraadpleegd en de gegevens mét URL en controle-/wijzigingsdatum worden bijgewerkt.

## Gegevens

### Eén gezaghebbende database

**`data/venues.json` is de enige bron van waarheid voor horecalocaties.** Voeg nieuwe locaties, correcties, openingstijden, sluitingstijden, websites, bron-URL's en controledatums direct in dit bestand toe. Houd de bestaande locatie-ID's stabiel en verifieer eerst op naam én adres of een zaak al voorkomt. Laat onbekende en tegenstrijdige gegevens expliciet als zodanig staan; overschrijf niet blind met resultaten uit een andere gids.

Excel- en CSV-bestanden zijn uitsluitend historische momentopnames of eenzijdige exports van de JSON; ze zijn geen tweede beheerdatabank en mogen **nooit** de actuele JSON automatisch overschrijven. Het bronnenregister (`data/source-register.json` en `.md`) wordt automatisch uit de JSON en onderzoeksnotities afgeleid; het is geen onafhankelijke database. Feedbackmeldingen zijn een afzonderlijk logboek en wijzigen horecagegevens niet zonder controle.

De **masterdatabase** is [`data/venues.json`](data/venues.json). Het project begon met een Utrechtse inventarisatie van **195 locaties** op 25 oktober 2026; daarna zijn Utrecht en heel Friesland verder onderzocht en uitgebreid. De actuele aantallen volgen uit de JSON. [TODO.md](TODO.md) is uitsluitend de open werkvoorraad. Veel openings-, sluitings- en laatste-toegangstijden blijven onbekend. De app kan **geen gegarandeerde binnenkomst** beloven.

Sluitingstijd onder openingsdag: **vrijdag 02:00 betekent zaterdagochtend 02:00**. Speciale waarden: `?` onbekend, `—` gesloten volgens bron, `Event` eventafhankelijk, `Varieert` geen vaste tijd. Onzekere locaties zijn gemarkeerd. De applicatie sluit expliciet besloten locaties standaard uit.

## Datumgebonden sluitingen en seizoensroosters

De normale dag-/tijdkeuze blijft een **weekdagfilter**. Onder **Meer filters → Datum** kun je optioneel een exacte kalenderdatum kiezen. Een datum synchroniseert de weekdag en wordt in de deeplink bewaard als `datum=JJJJ-MM-DD`. De knop **Nu** gebruikt de Nederlandse lokale datum; tussen 00:00 en 06:00 blijft de vorige uitgaansavond geselecteerd. Handmatig een andere weekdag kiezen wist de exacte datum.

Met een datum kan de site gedocumenteerde `date_closures` (inclusieve tijdelijke sluitingen) uitsluiten en voor `requires_date_schedule`-locaties uitsluitend binnen een bevestigde `date_schedules`-periode het juiste weekrooster gebruiken. Zonder exacte datum worden zulke seizoenslocaties veilig verborgen. Eenmalige sluitingen kunnen **zonder datum niet automatisch worden toegepast**. De applicatie neemt geen niet-geverifieerde feestdaguren, laatste toegang of heropeningen aan; uitzonderingen kunnen na broncontrole veranderen. De beschikbare datumlogica is nog geen volledig evenement-/reserveringsrooster.

De JSON-master behoudt ook aliasrecords met `duplicate_of` om oude IDs bruikbaar te houden. Die aliases staan op `selection: Nee` en verschijnen niet als tweede locatie. Kwaliteitsrapporten onderscheiden daarom masterrecords van fysiek onderscheiden locaties.

## Uiterste toegang en sluitingstijd

De database onderscheidt nu expliciet **uiterste toegang** (`last_entry`) van **sluiting** (`closing`). Beide zijn weekroosters. De applicatie toont **Binnen tot 22:00 · sluit 00:00** alleen als beide tijden bekend zijn én de uiterste toegang eerder valt. Wanneer een eindtijd of toegangstijd gebruikelijk is in plaats van gegarandeerd, verschijnt **≈**.

Het tijdsfilter gebruikt de vroegste grens: na de laatste toegang verdwijnt een zaak uit de resultaten, ook wanneer die nog niet gesloten is. Onbekende toegangstijden worden niet gegokt.

Voor toekomstige regio's kunnen expliciet gekoppelde, gecontroleerde gemeentelijke toelatingsregels gebruikt worden. Voor **Sneek** is de 02:00-uiterste toegang / 04:00-maximale sluiting voor *natte nachthoreca* volgens APV Súdwest-Fryslân vastgelegd, maar deze regel wordt niet automatisch op alle cafés toegepast. Zie [datadefinitie, voorbeeldzaken en officiële bronnen](data/admission-rules.md). Sneekse cafés zijn inmiddels individueel opgenomen; lokale regels zijn niet automatisch gelijk aan werkelijke sluitings- of laatste-toegangstijden.


## Uitbreiding: Friesland (29 oktober 2026)

De provinciale regio `friesland` omvat het **hele vasteland én de vier bewoonde Friese Waddeneilanden**. De eerste import omvat **184 locaties uit 59 woonplaatsen**; samen met Utrecht zijn het **408 records** (stand van deze import). De dekking is **nog niet uitputtend**: landelijke/provinciale gidsen vermelden honderden potentiële cafés en uitgaansgelegenheden, en ook kleine dorpen, seizoenslocaties en evenementen vragen vervolgonderzoek. Niets in de import claimt dat alle cafés in Fryslân zijn opgenomen.

Per nieuw record is de herkomst van naam/adres vastgelegd in `other_sources`; dit is een **gidsvermelding**, geen individueel bewijs dat de zaak momenteel open is. Voor de meeste Friese zaken staat `closing` op `?`, omdat een verifieerbaar weekrooster ontbreekt. Alleen expliciet gecontroleerde openings-/sluitingsroosters hebben `opening_source` / `closing_source` en een echte controledatum. De applicatie toont deze onbekenden bij een actief aankomsttijdfilter terecht niet als gegarandeerd open. De eerste import bevat tien gecontroleerde weekroosters. Een eventuele `last_entry` wordt pas gevuld wanneer de locatie of officiële bron die grens bevestigt; gemeentelijke normen zijn **geen** bedrijfstijden.

## Onderhoud en kwaliteit

- **[TODO.md](TODO.md):** enige werkvoorraad, op prioriteit; geen uitvoeringslog.
- **Uurlijkse taak:** voert de werkvoorraad uit in batches, breidt landelijk uit en verbetert bestaande locaties. Nieuwe locaties krijgen zo mogelijk in dezelfde batch gecontroleerde kaartposities; onopgeloste adressen blijven expliciet ongegeocodeerd.
- **Wekelijkse audit:** controleert datakwaliteit, dekking per provincie, publicatie, mobiel/desktop en de werkelijke voortgang van de uurlijkse taak; corrigeert zo nodig proces, code of werkvoorraad.

Gebruik bestaande scripts voor bulkwerk, maar verifieer de uitvoer. Een geocodescript of bronnenregister bewijst niet zelfstandig dat een zaak publiek toegankelijk of in bedrijf is. De masterdatabase bewaart bronlinks en echte controledatums; Git bewaart wijzigingshistorie.

## Filter op aankomsttijd

De hoofdvraag is: **waar kunnen we nog naar binnen?** Kies de uitgaansavond en het tijdstip waarop je wilt aankomen, of klik **Nu** om de actuele Nederlandse tijd te gebruiken. De filtering is **strikt later dan** de gekozen tijd: bij 04:00 valt een locatie met sluitingstijd 04:00 af; 05:00 blijft staan.

Tijdstippen na middernacht horen bij de ochtend na de gekozen uitgaansavond: *vrijdagavond, 04:00* betekent zaterdagochtend 04:00. De Nu-knop kiest tussen 00:00 en 05:59 de voorgaande uitgaansavond. Vanaf 06:00 kiest Nu de huidige kalenderdag; tussen 06:00 en 11:59 wordt de aankomsttijd als ochtend van diezelfde dag geïnterpreteerd (niet als volgende uitgaansnacht).

**Belangrijke beperking:** met alleen sluitingstijden kunnen we niet garanderen dat een zaak op dat moment daadwerkelijk open is of dat bezoekers dan nog worden toegelaten. Daarvoor zijn ook openingsuren en laatste-toegangstijden nodig. Onbekende sluitingstijden worden bij een actief tijdsfilter niet als open weergegeven.

## Kaartweergave en links

- Aankomsttijd: stappen van **30 minuten** in de keuzelijst; **Nu** gebruikt de exacte actuele tijd in Nederland.
- Alleen locaties met een sluitingstijd **strikt later dan** het gekozen tijdstip worden getoond. Waar een laatste-toegangstijd bekend is, wordt die ook toegepast. De meeste locaties hebben deze informatie nog niet.
- Grijze OpenStreetMap-ondergrond. Markers voor sluitingstijden blijven gekleurd.
- Elke locatiekaart biedt **Website** als een siteadres bekend is, anders expliciet **Website zoeken**. De bronvermelding en extra informatie staan in het bijbehorende kaartje, niet in een grote kaartpopup.

## Fouten melden (‘Klopt niet’)

De knop **Klopt niet** is voorlopig **uit de website verwijderd**, omdat de registratie nog niet is geactiveerd en de alternatieve GitHub-melding verwarrend werkte. De voorbereide Google Apps Script-logger en instructies blijven beschikbaar in [`feedback/`](feedback/README.md), zodat de functie later kan worden teruggezet zodra echte éénklik-registratie is aangesloten.

De markerselectie scrolt op mobiel **alleen horizontaal door de locatiekaartjes**. De pagina en kaart scrollen niet weg. De geselecteerde marker toont een **blijvend naamlabel**.

## Publiceren via GitHub Pages (gratis)

1. Maak een **openbare** repository `nogergensnaarbinnen` op https://github.com/new (zonder eigen domein nodig).
2. Plaats de inhoud van deze map in de root van de `main`-branch. Geen extra build of Node.js nodig.
3. Ga naar **Settings → Pages → Build and deployment → Source: GitHub Actions**.
4. De workflow **nogergensnaarbinnen publiceren** draait bij wijzigingen op `main`. Zo nodig start je die handmatig onder **Actions → nogergensnaarbinnen publiceren → Run workflow**. De workflow is bedoeld om gecontroleerde kaartposities via PDOK aan te vullen en de statische site te publiceren. Controleer de werkelijke workflow-uitkomst en de kaartdekking; het bestaan van de workflow garandeert geen geocodering of publicatie.
5. De openbare URL wordt `https://<gebruikersnaam>.github.io/nogergensnaarbinnen/` (bijvoorbeeld `https://paltenburg.github.io/nogergensnaarbinnen/`).

**Let op:** GitHub Actions moet `contents: write` mogen gebruiken om gecontroleerde coördinaten naar `data/venues.json` te committen. De workflow vraagt deze permissie aan. Als een repository-instelling dit tegenhoudt, ontbreken nog sommige kaartmarkers totdat de geocodes elders zijn opgeslagen.

## Lokaal openen

In de map van deze repository:

```bash
python -m http.server 8000
```

Open `http://localhost:8000/` in de browser. Bij een lokale eerste run zijn nog geen coördinaten beschikbaar, totdat `python scripts/geocode.py` via een internetverbinding is uitgevoerd.

## Uitbreiden naar andere steden

Voeg in `data/venues.json` een regio toe in `regions` en locaties met `region` gelijk aan die regio-ID en de juiste `city`, `country` en `address`. De viewer laat vervolgens automatisch meerdere regio's zien. Het geocodescript ondersteunt Nederlandse adressen via PDOK; voor buitenlandse regio's is een aparte geocoder nodig.

## Systematisch vergelijken met OpenStreetMap

Gebruik in GitHub Actions de handmatig te starten workflow **Controleer ontbrekende Utrechtse horeca in OSM**, of start lokaal `python scripts/audit_osm_venues.py`. Dit vraagt eenmalig de horecaobjecten van de **gemeente Utrecht** op via de Overpass API en vergelijkt namen en adressen met `data/venues.json`. Uitvoer is uitsluitend `data/osm-audit-report.json`: een **controlelijst met mogelijke ontbrekende zaken, duplicaten en adresconflicten**, geen tweede productiedatabase. Kandidaten mogen uitsluitend na controle van alcoholaanbod, publieke toegang, adres, actuele status en (waar mogelijk) officiële openingstijden rechtstreeks aan `data/venues.json` worden toegevoegd. Bij een geblokkeerde of onbereikbare Overpass-server mislukt de audit zonder `venues.json` te wijzigen. Bron: © OpenStreetMap contributors, ODbL; zie https://www.openstreetmap.org/copyright.

## Bronverversing

Het oorspronkelijke XLSX-bestand blijft uitsluitend als historische projectbron beschikbaar. **Bewerk altijd `data/venues.json` rechtstreeks.** Het oude script `scripts/export_from_xlsx.py` is alleen geschikt voor eenmalige initiële migratie naar een nog niet bestaande JSON en weigert een bestaande masterdatabase te vervangen. Push de JSON-wijziging naar `main`; de GitHub Actions-workflow kan vervolgens coördinaten bijwerken, het afgeleide bronnenregister regenereren en de webkaart publiceren.

## Techniek / gebruik

- Static HTML/CSS/JavaScript + [Leaflet](https://leafletjs.com/) en kaarttegels van [OpenStreetMap](https://www.openstreetmap.org/copyright), met zichtbare attributie.
- Gratis Nederlandse geocodering via [PDOK Locatieserver](https://www.pdok.nl/pdok-locatieserver), tijdens databaseonderhoud of publicatie, **niet bij iedere bezoeker**.
- De site is openbaar en heeft geen login, analytics, serverbackend of betaalde API-sleutels.
- Gebruik de OpenStreetMap-tegels volgens hun [Tile Usage Policy](https://operations.osmfoundation.org/policies/tiles/).
