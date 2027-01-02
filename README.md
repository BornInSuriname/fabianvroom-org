# FabianVroom.org 6.0

De publicatiebranch is `release/fabianvroom-org-2.0`. De domeinnaam en de publicatieroute zijn ongewijzigd.

## Redactie

1. Open `/beheer/#redactie` om voor de zeven openbare pagina’s titels, zoekbeschrijvingen en inleidingen te bewerken. Kies daar ook een uitgelicht nummer. De tekst staat alleen in het venster. Download het voorstel voor je de pagina sluit.
2. Laat het volledige voorstel eerst privé controleren. Vergelijk het met de nieuwste versie, zodat je latere wijzigingen behoudt. Plaats uitsluitend goedgekeurde openbare tekst in `scripts/redactie.json` in een lokale werkkopie. Dossiers, datums, bronnen, liedjes en verhalen staan in de gelijknamige pagina’s van `scripts/templates/`. Behoud bestaande deellinks.
3. Bouw met `python3 -B scripts/build-platform.py`. Controleer het verschil en test de gewijzigde pagina’s. De generator bouwt ook de kaart op de startpagina, de metadata en de sitemap. Bewerk de gegenereerde pagina’s niet los.
4. Maak voor een publicatie een herstelpunt van de actuele publicatiebranch. Open daarna een pull request en controleer de tests en de publicatiebron. Elke branch en de geschiedenis zijn openbaar. Publiceer nooit privéconcepten, exports, toegangslijsten of sleutels.

## Controle

Gebruik Python met Playwright en zet CHROMIUM op het pad naar een geïnstalleerde Chrome- of Chromium-browser. Voer `python3 -IB scripts/test-v6.py` uit in een volledige werkkopie. De controle gebruikt lokaal fictieve familiegegevens en een nagebootste speler. Met AXE_PATH naar een lokale axe.min.js worden ook de automatische toegankelijkheidsregels uitgevoerd. Bij een bewuste uitbreiding van de muziekcatalogus moeten de verwachte aantallen en zoekproeven mee veranderen.

De publieke waaier en de openbare atlas halen dezelfde vrijgegeven gegevens op. Het archief op het subdomein heeft een eigen selectie. Het besloten familiebeheer blijft bij Google. Controleer voor een bronwijziging ook de integriteit van beide bestaande toegangslinks en houd de besloten boom buiten deze publicatie.

Herstel door de publicatiecommit in een nieuwe wijziging terug te draaien. Vergelijk met het laatste herstelpunt en controleer tussentijdse wijzigingen. Herhaal de tests en controleer na publicatie het domein, de privacytekst bij het buurtbericht en beide toegangsroutes.
