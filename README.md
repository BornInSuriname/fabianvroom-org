# Fabian Vroom — persoonlijk platform 2.0

Zeven statische routes voor het persoonlijke platform. Geen tracking, externe lettertypen, contactdatabase of privéfamiliegegevens. De twee familiepagina's verwijzen naar hun gescheiden diensten; het besloten platform is geen deel van deze repository.

## Bouwen en testen

`python3 scripts/build-platform.py` genereert de pagina's, sitemap en robots.txt. `python3 -m http.server 8768` serveert de site lokaal. De zeven hoofdpagina’s werken zonder JavaScript. Oude archieflinks gebruiken een kleine, begrensde doorverwijzing met een handmatige uitwijklink. Lokale kwaliteitscontrole: `python3 scripts/check-platform.py` (Python Playwright en Chromium).

De huidige GitHub Pages-site is beschikbaar via https://borninsuriname.github.io/. De releasebranch is geen domeinpublicatie. `fabianvroom.org` en `www` sturen op het gecontroleerde uitgangspunt nog naar het openbare familiearchief. De DNS-zone gebruikt Name.com. Raadpleeg de verantwoordelijke voor het domein vóór een omschakeling. Behoud de afzonderlijke familiearchiefhost, mail- en verificatierecords. Herstel bij problemen de oorspronkelijke DNS-/forwardingconfiguratie en, als de GitHub Pages-bron is gewijzigd, het oude websitecommit.

## Bronnen en behoud

- Officiële kanalen: [Spotify](https://open.spotify.com/artist/5mSbaJEE18XgHTsqCXowx8), [YouTube](https://www.youtube.com/@iamfabianvroom), [TikTok](https://www.tiktok.com/@iamfromu).
- Releasegegevens en bijbehorende coverbeelden: publieke Spotify-releasepagina's van FROMU. Videolinks komen uit de openbare kanaalvideo's van FROMU.
- Bestuurlijk: Gemeente Amsterdam en BIJ1 Amsterdam. Het historische campagneproject blijft op zijn oorspronkelijke GitHub Pages-adres bereikbaar. De bestaande campagnealias in deze repository blijft ongewijzigd.
- Herstelpunt vóór 2.0: `b6c546be8c2727e0e5711342d749ed9e6b3d1b9a`.

## Familiekring-domein

Gebruik voorlopig de geverifieerde workers.dev-inlogomgeving. WebAuthn-passkeys, browsersessies en lokale, versleutelde toegang zijn aan de bestaande origin gebonden. Neem geen bestaand account, activeringslink of sleutel over via DNS alleen. Houd de oude origin actief en zet de nieuwe route pas om nadat persoonlijke aanmelding, een onafhankelijk herstelpad en vrijgegeven toegang op Android aantoonbaar zijn getest.

Na een nieuwe build: voer `python3 scripts/build_compatibility.py .` eenmaal uit. Hiermee werken assets en interne links zowel op de GitHub-projectprefix als op het hoofddomein en blijven oude archieflinks bruikbaar. Test ook `CHROMIUM=/pad/naar/chromium python3 scripts/check_compatibility.py`. Dit speciale project dient als publicatiebron voor het hoofddomein; koppel het niet aan de algemene GitHub-gebruikerssite.
