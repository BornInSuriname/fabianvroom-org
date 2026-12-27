# Fabian Vroom · Stamboom

De zes pagina’s hebben één gedeelde ingang voor de familiegeschiedenis op /stamboom/. De twee eerdere adressen verwijzen naar deze ingang. De openbare waaier leest alleen historie.js. Neem hier nooit een volledige export of privéatlas op. De aanmelding en toegang tot afgeschermde gegevens blijven bij de afzonderlijke familiedienst. Herstel de voorgaande website zo nodig met een revert van de stamboomwijziging. Herstelpunt 31890675b1b1f9d7c9ffc33824757c307bd29269.

## Beheer

Bewerk de bron in `scripts/templates/`. De kop en voet zijn gedeeld. De vormgeving staat in `assets/studio.css`, de menubediening in `assets/navigation.js`. De lettertypen zijn lokaal opgenomen met de licenties in `assets/fonts-OFL.txt`. De illustraties zijn speciaal voor de site gegenereerd. Het portret op de muziekpagina meet 1086 × 1448 pixels.

Herstelpunt vóór de restyling is `9cb0575a799bc0af4648463968b509312958cb49`. Draai bij problemen alleen de nieuwe publicatiecommit terug en controleer de routes opnieuw.

## Bouwen en testen

`python3 scripts/build-platform.py` genereert zeven pagina’s op basis van `scripts/templates`. Bij nieuwe routes ook sitemap.xml en robots.txt controleren. `python3 -m http.server 8768` serveert de site lokaal. De zeven hoofdpagina’s werken zonder JavaScript. Oude archieflinks gebruiken een kleine, begrensde doorverwijzing met een handmatige uitwijklink. Lokale kwaliteitscontrole: `python3 scripts/check-platform.py` (Python Playwright en Chromium).

Productie: https://fabianvroom.org via GitHub Pages op `release/fabianvroom-org-2.0`, met Cloudflare als DNS-beheer. Deze versie wijzigt geen DNS, domeinverificatie of authenticatie. Herstel een inhoudsroluit met een revert van de release-merge, of herstel de exacte broninhoud vanaf `checkpoint/digital-identity-3-prelaunch` (e8ff2c1). Behoud CNAME, de Pages-publicatiebron, HTTPS en de gekoppelde diensten.

Voor deze editie: `python3 scripts/build-platform.py && python3 scripts/build_compatibility.py .`. Test met `AXE_PATH=/pad/naar/axe.min.js CHROMIUM=/pad/naar/chromium python3 scripts/check-platform.py` en `CHROMIUM=/pad/naar/chromium python3 scripts/check_compatibility.py`. De persoonlijke pagina’s lekken geen stamboomgegevens en laden geen embeds, trackers of lettertypen van derden. Het verhaal bij Een Dosis Suriname is door Fabian zelf geschreven.

## Bronnen en behoud

- Officiële kanalen: [Spotify](https://open.spotify.com/artist/5mSbaJEE18XgHTsqCXowx8), [YouTube](https://www.youtube.com/@iamfabianvroom), [TikTok](https://www.tiktok.com/@iamfromu).
- Releasegegevens en bijbehorende coverbeelden: publieke Spotify-releasepagina's van FROMU. Videolinks komen uit de openbare kanaalvideo's van FROMU.
- Bestuurlijk: Gemeente Amsterdam en BIJ1 Amsterdam. Het historische campagneproject blijft op zijn oorspronkelijke GitHub Pages-adres bereikbaar. De bestaande campagnealias in deze repository blijft ongewijzigd.
- Herstelpunt vóór 2.0: `b6c546be8c2727e0e5711342d749ed9e6b3d1b9a`.

## Familiekring-domein

Gebruik voorlopig de geverifieerde workers.dev-inlogomgeving. WebAuthn-passkeys, browsersessies en lokale, versleutelde toegang zijn aan de bestaande origin gebonden. Neem geen bestaand account, activeringslink of sleutel over via DNS alleen. Houd de oude origin actief en zet de nieuwe route pas om nadat persoonlijke aanmelding, een onafhankelijk herstelpad en vrijgegeven toegang op Android aantoonbaar zijn getest.

Na een nieuwe build: voer `python3 scripts/build_compatibility.py .` eenmaal uit. Hiermee werken assets en interne links zowel op de GitHub-projectprefix als op het hoofddomein en blijven oude archieflinks bruikbaar. Test ook `CHROMIUM=/pad/naar/chromium python3 scripts/check_compatibility.py`. Dit speciale project dient als publicatiebron voor het hoofddomein; koppel het niet aan de algemene GitHub-gebruikerssite.

## Releasekandidaat Roots, Identity & Community (afgeschermd)

Test na het bouwen ook `python3 scripts/check-links.py` en `python3 scripts/check-release-rc.py`. Het laatste script gebruikt uitsluitend fictieve negatieve fixtures. De Familiekring-knop gebruikt de bestaande HTTPS-doorverwijzing; oude Workers-inlog is de terugval. De eigenlijke authenticatie en gegevensopslag blijven ongewijzigd. De alleen-lezen privacy-evaluatie van het afzonderlijke openbare archief staat in het uitvoeringsdossier. Neem geen archiefprofielen op in deze repository.

Herstel voor deze kandidaat: bewaar `2b4d7675932c0dc8e4068bab14e1b5f6978305b0` als ongewijzigde productiebasis. Voer uitsluitend na expliciete vrijgave en onafhankelijke broncontrole een gerichte fast-forward uit met behoud van Pages, DNS en de bestaande koppelingen. Bij regressie: revert uitsluitend de kandidaatcommits op de publicatiebranch, herpubliceer de gecontroleerde vorige bestanden en controleer de zeven routes en oude archieflinks. Geen force-push, domeinwijziging of cache-/DNS-experiment nodig voor inhoudelijk herstel.
