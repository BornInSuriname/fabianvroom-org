from pathlib import Path
from html import escape
BASE='https://fabianvroom.org'
ARCHIVE='https://mifamiribuku.fabianvroom.org'
FAMILY='https://familiekring-productie.fvroom.workers.dev'
SPOT='https://open.spotify.com/artist/5mSbaJEE18XgHTsqCXowx8'
YT='https://www.youtube.com/@iamfabianvroom'
TIK='https://www.tiktok.com/@iamfromu'
GEM='https://www.amsterdam.nl/samenstelling-stadsdeelcommissie-zuidoost/'
CAMP='https://borninsuriname.github.io/Fabian-Vroom-ZuidOost/'
BIJ='https://amsterdam.bij1.org/stadsdeelcommissies'
WHATSAPP='https://wa.me/31619299232'
EMAIL='mailto:fabianvroom@outlook.com'
routes={'':'Start','over-mij':'Over mij','fromu':'FROMU','mifamiribuku':'Mi Famiri Buku','familiekring':'Familiekring','maatschappij':'Maatschappij & Politiek','contact':'Contact'}
def path(slug):return '/'+(slug+'/' if slug else '')
def link(url,label,cls='action'):return f'<a class="{cls}" href="{escape(url,quote=True)}">{escape(label)}</a>'
contact_buttons=link(WHATSAPP,'Contact via WhatsApp','btn')+link(EMAIL,'Stuur een e-mail','btn')
def card(title,tag,body,url=None,label=None,icon=None,tone=''):
    ico=f'<span class="icon" aria-hidden="true">{escape(icon)}</span>' if icon else ''
    return f'<article class="card" data-tone="{tone}"><div class="topline"><p class="eyebrow">{escape(tag)}</p>{ico}</div><h3>{escape(title)}</h3><p>{body}</p>{link(url,label) if url else ""}</article>'
def wrap(label,body,slug,title,tag,lead,redirect=None,noindex=False):
    hero_art={
        '':'<img class="cities" src="/assets/twee-steden.svg" alt="" width="600" height="460">',
        'fromu':'<div class="fromu-visual"><span aria-hidden="true">F / M</span><img src="/assets/alles-in-mij.webp" alt="Cover van Alles In Mij" width="300" height="300"><p>Alles In Mij <small>FROMU</small></p></div>',
        'mifamiribuku':'<div class="emblem-stage"><img src="/assets/mi-famiri-buku-embleem.webp" alt="Officieel embleem van Mi Famiri Buku" width="160" height="160"></div>',
    }.get(slug,'')
    cta = '<div class="start"><a href="#projecten">Ontdek mijn werk <span aria-hidden="true">↓</span></a><a href="/over-mij/">Over mij</a></div>' if not slug else ""
    section=f'<div class="sections wrap">{body}</div>'
    nav=''.join(f'<a href="{path(p)}"'+(' aria-current="page"' if p==slug else '')+f'>{escape(n)}</a>' for p,n in routes.items())
    file=f'{slug}/index.html' if slug else 'index.html'
    target=Path(file); target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(f'''<!doctype html>
<html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(label)} | Fabian Vroom</title><meta name="description" content="{escape(lead,quote=True)}">
<link rel="canonical" href="{BASE}{path(slug)}"><meta name="theme-color" content="#243A32">
<meta property="og:type" content="website"><meta property="og:title" content="{escape(label,quote=True)} | Fabian Vroom"><meta property="og:description" content="{escape(lead,quote=True)}"><meta property="og:url" content="{BASE}{path(slug)}">
{'<meta name="robots" content="noindex,follow">' if noindex else ''}
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; script-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'; object-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="stylesheet" href="/assets/platform.css"><link rel="icon" href="/assets/fv.svg" type="image/svg+xml">
</head><body data-page="{slug or 'home'}"><a class="skip" href="#inhoud">Direct naar de inhoud</a>
<header><div class="bar wrap"><a class="brand" href="/"><img class="brand-portrait" src="/assets/fabian-vroom-portret.webp" width="38" height="38" alt=""> Fabian Vroom</a><button class="menu" type="button" aria-expanded="false" aria-controls="links" hidden>Menu</button><nav id="links" aria-label="Hoofdnavigatie">{nav}</nav></div></header><script src="/assets/menu.js"></script>
<main id="inhoud" tabindex="-1"><section class="hero"><div class="hero-inner wrap{' sub' if slug and not hero_art else ''}"><div><p class="eyebrow">{escape(tag)}</p><h1>{escape(title)}</h1><p>{escape(lead)}</p>{cta}</div>{hero_art}</div></section>{section}</main>
<footer class="bottom" id="contact"><div class="wrap"><p><strong>Fabian Vroom</strong><br>Paramaribo • Amsterdam</p><p><a href="/contact/">Contact en samenwerking</a><br><a href="/#projecten">Bekijk mijn projecten</a></p></div></footer>
</body></html>
''',encoding='utf-8')
def grid(cards):return '<div class="grid">'+''.join(cards)+'</div>'
opening='<div class="grid themes" aria-label="Vier hoofdthema’s">'+''.join([
card('FROMU','Muziek','Als FROMU maak ik muziek over geloof, liefde en identiteit. Je hoort er hiphop, gospel, dancehall, reggae en soul in.','/fromu/','Ontdek FROMU','♫',''),
card('Mi Famiri Buku','Wi Rutu, Wi Tori','Ik zoek uit waar onze familie vandaan komt en leg vast wat anders verloren kan gaan.','/mifamiribuku/','Ontdek Mi Famiri Buku','✦','green'),
card('Familiekring','Verbonden door familie','Voor familie: bekijk de stamboom en de profielen waarvoor je toegang hebt.','/familiekring/','Naar Familiekring','◎','sand'),
card('Maatschappij','Betrokkenheid & verandering','Lees waar ik me als stadsdeelcommissielid in Zuidoost voor inzet en bekijk het campagnearchief.','/maatschappij/','Mijn werk in Zuidoost','+','')])+'</div>'
wrap('Persoonlijk platform','<section id="projecten" aria-labelledby="werelden"><div class="intro"><p class="eyebrow">Muziek, familie en Zuidoost</p><h2 id="werelden">Waar ik aan werk</h2><p>Ik maak muziek als FROMU, leg onze familiegeschiedenis vast en zet me in voor Amsterdam Zuidoost.</p></div>'+opening+'<div class="buttons bridge"><a id="over-mij" class="action" href="/over-mij/">Meer over mij en mijn digitale projecten</a><a id="themas" class="action" href="/maatschappij/">Mijn maatschappelijke thema’s</a></div></section>' , '', 'Fabian Vroom','PARAMARIBO • AMSTERDAM','Mijn roots. Mijn verhaal. Mijn bijdrage.')
wrap('Over mij','''<div class="about"><div class="reading"><h2>Van Paramaribo naar Zuidoost</h2><p>Ik ben geboren in Paramaribo. In 2002 kwam ik naar Nederland. Nu woon ik in Amsterdam Zuidoost en werk ik als trambestuurder.</p><p>Ik maak muziek als FROMU, in het Nederlands, Engels en Sranantongo. Met Mi Famiri Buku wil ik onze familiegeschiedenis doorgeven. Ik wil dat volgende generaties niet alleen de namen kennen, maar ook weten wie de mensen achter die namen waren.</p><p>Mijn bijdragen aan Zuidoost en mijn vroegere campagne vind je onder Maatschappij.</p>'''+link('/maatschappij/','Lees over mijn maatschappelijke werk')+'''</div><aside class="card"><p class="eyebrow">Ook op deze site</p><h2>Wat ik maak</h2><p>Naast muziek en familiegeschiedenis bouw en verken ik praktische digitale hulpmiddelen.</p>'''+link('https://borninsuriname.github.io/ai-automation-lab/','Open het Fabian AI Command Center')+'''<br>'''+link('https://github.com/BornInSuriname','Bekijk mijn openbare repositories')+'''</aside></div>''','over-mij','Over mij','Achtergrond & biografie','Geboren in Suriname. Thuis in Amsterdam Zuidoost.')
tracks=[
('Alles In Mij','0Qqn8uSjLWUZCSGk1wewQx','alles-in-mij','41y0aa4XfHk'),
('Bij U Hoef Ik Niet Sterk Te Zijn','44jyHwauKoHs1BiSMYdrrR','bij-u','bMuVjKJ1YMA'),
('Onze Vader, Mijn Herder','2N03JSBRKjVZRCixV4qHFS','onze-vader','caD4884JgqA'),
('Ik Loop Niet Alleen','0kkQbEDLcNCA8iI4bGnTbp','ik-loop','fWUhFLnntqA')]
trackcards=''.join(f'<article class="card"><img class="cover" src="/assets/{art}.webp" width="300" height="300" loading="lazy" alt=""><p class="eyebrow">Release · 2026</p><h3>{escape(name)}</h3><div class="buttons">{link("https://open.spotify.com/track/"+sid,"Luister naar "+name+" op Spotify")}{link("https://www.youtube.com/watch?v="+yid,"Bekijk op YouTube")}</div></article>' for name,sid,art,yid in tracks)
videos=grid([card('Suriname, mijn medicijn','Video','Een muzikale ode aan Suriname.','https://www.youtube.com/watch?v=8AWkbqavQt4','Bekijk Suriname, mijn medicijn'),card('More Than the Blessings','Video','Surinaamse gospel en dancehall.','https://www.youtube.com/watch?v=4Fp0vPYaqWQ','Bekijk More Than the Blessings')])
wrap('FROMU','''<section class="reading"><h2>Music &amp; Creativity</h2><p>Ik ben Fabian Vroom. Als artiest heet ik FROMU, uitgesproken als FROH-MOE. Ik maak hiphop, gospel, dancehall, reggae en soul. Ik schrijf in het Nederlands, Engels en Sranantongo over geloof, liefde en wie ik ben.</p><div class="buttons">'''+link(SPOT,'Spotify','btn')+link(YT,'YouTube','btn')+link(TIK,'TikTok','btn')+'''</div></section><section class="story" aria-labelledby="dosis"><p class="eyebrow">Achter het nummer</p><h2 id="dosis">Een Dosis Suriname</h2><blockquote>Ik schreef ‘Een Dosis Suriname’ omdat, ondanks alle negatieve berichten over mijn geboorteland, het verlangen naar huis nooit is verdwenen. Suriname is niet perfect, maar het is mijn land, mijn roots en een stukje van mijn hart dat ik elke dag mis.</blockquote></section><section aria-labelledby="releases"><h2 class="intro" id="releases">Releases</h2><div class="grid release-grid">'''+trackcards+'''</div></section><section aria-labelledby="video"><h2 class="intro" id="video">Video’s</h2>'''+videos+'</section>' ,'fromu','FROMU','Artiestenplatform','Muziek over geloof, liefde, identiteit en het leven.')
heritage='''<div class="heritage-stack">
<section class="about" aria-labelledby="erfgoed">
  <div class="reading">
    <p class="eyebrow">Suriname · Coronie · Paramaribo</p>
    <h2 id="erfgoed">Van een naam naar een verhaal</h2>
    <p><cite>Mi Famiri Buku</cite> betekent ‘mijn familieboek’. <span lang="srn">Wi Rutu, Wi Tori</span> staat voor onze wortels en ons verhaal. Ik begon hiermee om onze familiegeschiedenis vast te leggen en door te geven. Ik wil weten wie onze voorouders waren, hoe ze leefden en wat ze hebben achtergelaten.</p>
    <p>Coronie en Paramaribo zijn terugkerende plekken in het onderzoek. Familiepapieren, archiefakten en herinneringen helpen ons te begrijpen waar mensen vandaan kwamen en hoe hun levens met elkaar verbonden waren.</p>
  </div>
  <aside class="card heritage-book" data-tone="sand" aria-labelledby="familieboek">
    <img class="heritage-emblem" src="/assets/mi-famiri-buku-embleem.webp" alt="" width="160" height="160">
    <div><p class="eyebrow">Het familieboek</p><h2 id="familieboek">Op papier voor later</h2></div>
    <p>In het boek staan verhalen naast stamboomschema’s en bronverwijzingen. Zo kun je lezen over familieleden én zelf terugvinden waar een gegeven vandaan komt. De volledige familieversie staat niet openbaar.</p>
    <a class="action" href="#bijdragen">Vraag naar het familieboek</a>
  </aside>
</section>
<section class="reading" aria-labelledby="bronnen">
  <p class="eyebrow">Genealogisch onderzoek</p>
  <h2 id="bronnen">Van familieverhaal naar archiefstuk</h2>
  <p>Een naam kan op meerdere manieren gespeld zijn. Daarom vergelijken we niet alleen namen, maar ook datums, plaatsen en andere gegevens uit de oorspronkelijke stukken. Een bronvermelding vertelt waar iets vandaan komt; ze bewijst niet automatisch een familieband.</p>
  <p>We houden vastgelegde gegevens, familieherinneringen en open vragen uit elkaar. Een kind dat niet in een register is gevonden, is bijvoorbeeld geen bewijs dat het er niet was.</p>
  <ul class="heritage-sources">
    <li><a href="https://www.nationaalarchief.nl/onderzoeken/zoekhulpen/suriname-slavenregisters-1816-1863">Nationaal Archief: Surinaamse slavenregisters</a></li>
    <li><a href="https://www.nationaalarchief.nl/onderzoeken/zoekhulpen/suriname-en-de-nederlandse-antillen-vrijverklaarde-slaafgemaakten">Nationaal Archief: emancipatie in 1863</a></li>
    <li><a href="https://www.nationaalarchief.nl/onderzoeken/index/nt00453">Nationaal Archief: Surinaamse volkstelling van 1921</a></li>
  </ul>
  <p><a class="action" href="https://mifamiribuku.fabianvroom.org/">Open het openbare familiearchief</a></p>
</section>
<section class="grid heritage-actions" aria-label="Bijdragen en Familiekring">
  <article class="card" data-tone="sand" id="bijdragen">
    <p class="eyebrow">Aanvullingen, bronnen en correcties</p>
    <h2>Heb je iets dat helpt?</h2>
    <p>Een oude brief, foto, akte of herinnering kan een verhaal aanvullen. Noem liefst de datum, plaats en vindplaats, of van wie je het verhaal hoorde. Vermeld geen gevoelige gegevens in je eerste bericht.</p>
    <a class="action" href="/contact/#erfgoed-contact">Geef een aanvulling of correctie door</a>
  </article>
  <article class="card" data-tone="green">
    <p class="eyebrow">Besloten toegang</p>
    <h2>Familiekring</h2>
    <p>Familieleden met toegang kunnen de voor hen vrijgegeven stamboom en profielen bekijken. De uitgebreide interactieve stamboom hoort thuis in deze besloten omgeving.</p>
    <a class="btn" href="/familiekring/">Naar Familiekring</a>
  </article>
</section>
</div>'''
wrap('Mi Famiri Buku',heritage,'mifamiribuku','Mi Famiri Buku','Wi Rutu, Wi Tori','Surinaamse wortels, familieverhalen en onderzoek. Voor wie wil weten waar we vandaan komen.')
wrap('Familiekring','<div class="reading"><h2>Inloggen bij Familiekring</h2><p>Open Familiekring en vul je persoonlijke pincode van zes cijfers in. Begint je code met een nul? Vul die ook in.</p>'+link(FAMILY,'Open Familiekring','btn')+'''
<section><h3>Voor het eerst op dit toestel?</h3>
<p>Kies op het inlogscherm <strong>Eerste keer op dit toestel?</strong> en volg de stappen. Heb je nog geen toegang of ben je je pincode kwijt? Neem contact op met de beheerder. Houd je pincode voor jezelf.</p></section>
<p>Wil je eerst meer lezen over onze familiegeschiedenis? <a href="/mifamiribuku/">Ontdek Mi Famiri Buku</a>.</p></div>''','familiekring','Familiekring','Verbonden door familie','Bekijk je vrijgegeven stamboom in een besloten omgeving.',noindex=True)
pol=grid([card('Stadsdeelcommissie Zuidoost','Officiële rol','Lid van de stadsdeelcommissie Amsterdam Zuidoost voor BIJ1. Voor de actuele samenstelling en officiële contactgegevens:','https://www.amsterdam.nl/stadsdelen/zuidoost/bestuur/samenstelling-stadsdeelcommissie/','Bekijk Gemeente Amsterdam'),card('BIJ1 Amsterdam','Partijbron','Voor officiële partijstandpunten en de vertegenwoordiging van BIJ1. Verkiezingsteksten zijn geen actuele toezeggingen. ',BIJ,'Naar BIJ1 Amsterdam',tone='sand'),card('Campagnewebsite 2026','Historisch archief','De oorspronkelijke campagnepagina blijft intact. Speerpunten, steminformatie en bijdragen zijn te lezen in hun oorspronkelijke context.',CAMP,'Open het campagnearchief'),card('Openbare bijdragen en dossiers','Bestuurlijke bron','Raadpleeg gepubliceerde stukken en vergaderingen via het bestuurlijke informatiesysteem van de gemeente.', 'https://amsterdam.raadsinformatie.nl/','Zoek openbare vergaderstukken',tone='green')])
wrap('Maatschappij & Politiek','''<section id="themas"><div class="intro"><h2>Betrokkenheid &amp; verandering</h2><p class="note">Mijn werk voor Zuidoost heeft hier een eigen plek. Je vindt hieronder waar je de officiële stukken kunt lezen, naast het materiaal uit de campagne van 2026. Deze site is geen spreekbuis van de partij.</p></div>'''+pol+'''</section><section class="reading" id="projecten"><h2>Openbare projecten</h2>'''+link('https://borninsuriname.github.io/ai-automation-lab/','Fabian AI Command Center')+'''<br>'''+link('https://github.com/BornInSuriname/Fabian-Zuidoost','Oudere campagnerepository')+'''</section>''','maatschappij','Maatschappij & Politiek','Amsterdam Zuidoost','Mijn maatschappelijke betrokkenheid, bestuurlijk werk en openbare publicaties.')
wrap('Contact','<div class="grid">'+('<article class="card" data-tone="green" id="algemeen-contact"><p class="eyebrow">Algemeen</p><h2>Contact en samenwerking</h2><p>Voor vragen over muziek, cultuur en digitale projecten kun je me bereiken via WhatsApp of e-mail.</p><div class="buttons">'+contact_buttons+'</div></article>')+card('Vragen over stadsdeelwerk','Maatschappij & Politiek','Voor bestuurlijke vragen gebruik je de officiële contactgegevens zoals vermeld door de gemeente.','https://www.amsterdam.nl/stadsdelen/zuidoost/bestuur/samenstelling-stadsdeelcommissie/','Bekijk de officiële contactgegevens')+'</div><section class="reading heritage-contact" id="erfgoed-contact"><h2>Mi Famiri Buku</h2><p>Wil je een historische bron, familieverhaal of correctie doorgeven of iets vragen over het familieboek? Stuur me een bericht via WhatsApp of e-mail. Omschrijf eerst kort waar het over gaat. Stuur geen gevoelige gegevens in je eerste bericht.</p>'+'<div class="buttons">'+contact_buttons+'</div></section>','contact','Contact','Contact en samenwerking','Wil je samenwerken of iets met me delen? Hier vind je het juiste contactpunt.')
Path('robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+BASE+'/sitemap.xml\n')
Path('sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{path(r)}</loc></url>' for r in routes if r!='familiekring')+'</urlset>\n')
