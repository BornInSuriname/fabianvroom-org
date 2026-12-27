# FabianVroom.org 5.0

De zeven publieke pagina’s, de toegangspagina en twee doorverwijzingen komen uit scripts/templates via python3 scripts/build-platform.py. De muziekselectie, het dossier en het uitgelichte verhaal op de homepage volgen de lokale inhoud bij het bouwen. Plaats de nieuwste gecontroleerde bijdrage bovenaan. Externe diensten publiceren hier niet zelfstandig.

Run scripts/check-platform.py met Python, Playwright en CHROMIUM ingesteld op de lokale browser. De publieke tests gebruiken geen persoonsgegevens uit de besloten atlas. De ingebouwde speler maakt uitsluitend na keuze verbinding met Spotify.

De interactieve historische waaier staat in stamboom/. De private viewer op /toegang/ opent alleen een extern bewaarde versleutelde kopie met een apart sleutelbestand. De viewer heeft geen accountdatabase of serveropslag. Bewaar geen export, sleutel, testkopie, privéfoto of toegangscode in deze repository. Een update van de besloten atlas vereist nieuwe lokale versleuteling en controle van de bestands- en scripthashes. De toegang tot reeds uitgegeven kopieën kan niet individueel worden ingetrokken.

Het vorige publicatiepunt staat op checkpoint/voor-v5-18721f6. Draai bij problemen de publicatiecommit terug met een nieuwe commit. Controleer voor een terugkeer eerst de oude verwijzingen naar externe diensten.
