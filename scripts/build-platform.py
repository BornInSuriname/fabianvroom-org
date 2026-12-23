from pathlib import Path
from html import escape
import hashlib,json
def asset(name):
    return "/assets/"+name+"?v="+hashlib.sha256(Path("assets",name).read_bytes()).hexdigest()[:10]
BASE='https://fabianvroom.org'
ARCHIVE='https://mifamiribuku.fabianvroom.org'
FAMILY='https://familiekring.fabianvroom.org/'
FAMILY_FALLBACK='https://familiekring-productie.fvroom.workers.dev/'
SPOT='https://open.spotify.com/artist/5mSbaJEE18XgHTsqCXowx8'
YT='https://www.youtube.com/@iamfabianvroom'
TIK='https://www.tiktok.com/@iamfromu'
GEM='https://www.amsterdam.nl/samenstelling-stadsdeelcommissie-zuidoost'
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
        '':f'<img class="cities" src="{asset("twee-steden.svg")}" alt="" width="640" height="360">',
        'fromu':'<div class="fromu-visual"><img src="/assets/alles-in-mij.webp" alt="Cover van Alles In Mij" width="300" height="300"></div>',
        'mifamiribuku':'<div class="emblem-stage"><img src="/assets/mi-famiri-buku-embleem.webp" alt="Officieel embleem van Mi Famiri Buku" width="160" height="160"></div>',
    }.get(slug,'')
    cta = '<div class="start"><a href="#onderwerpen">Bekijk de thema’s <span aria-hidden="true">↓</span></a><a href="/over-mij/">Mijn verhaal</a></div>' if not slug else ""
    if slug=='fromu':
        cta='<div class="start">'+link('https://open.spotify.com/track/'+tracks[0][1],'Luister naar Alles In Mij','play')+link('#releases','Alle nummers','more')+'</div>'
    if slug=='mifamiribuku':
        cta='<div class="start">'+link(ARCHIVE+'/','Open het openbare archief','archive-link')+link('/familiekring/','Naar Familiekring','btn')+link('#bijdragen','Verhaal delen','more')+'</div>'
    if slug=='familiekring':
        cta='<div class="start">'+link(FAMILY,'Open Familiekring','btn')+link('#hulp','Hulp bij inloggen','more')+'</div>'
    if slug=='maatschappij':
        cta='<div class="start">'+link(GEM,'Bekijk de officiële commissiepagina','official')+link('#themas','Mijn inzet','more')+'</div>'
    if slug=='over-mij':
        hero_art='<img class="portrait" src="/assets/fabian-vroom-portret.webp" width="150" height="200" alt="Fabian Vroom">'
    roles = '<p class="identity-note">Familieman, trambestuurder bij GVB en stadsdeelcommissielid in Amsterdam Zuidoost.</p>' if not slug else ''
    share_path,share_alt,share_size = (
        ('/assets/alles-in-mij.webp','Cover van Alles In Mij',(300,300)) if slug=='fromu' else
        ('/assets/paramaribo-amsterdam.jpg','Fabian Vroom · Paramaribo en Amsterdam aan het water',(1200,630))
    )
    description=lead if slug else "Fabian Vroom, trambestuurder bij GVB, familieman en stadsdeelcommissielid in Amsterdam Zuidoost. Ik verdiep me in mijn Surinaamse roots en schrijf muziek als hobby."
    schema=''
    if slug in ('','over-mij','fromu'):
        person={'@context':'https://schema.org','@type':'Person','@id':BASE+'/#fabian','name':'Fabian Vroom','alternateName':'FROMU','url':BASE+'/','sameAs':[SPOT,YT,TIK]}
        schema='<script type="application/ld+json">'+json.dumps(person)+'</script>'
    section=f'<div class="sections wrap">{body}</div>'
    nav=''.join(f'<a href="{path(p)}"'+(' aria-current="page"' if p==slug else '')+f'>{escape(n)}</a>' for p,n in routes.items())
    file=f'{slug}/index.html' if slug else 'index.html'
    target=Path(file); target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(f'''<!doctype html>
<html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(label)} | Fabian Vroom</title><meta name="description" content="{escape(description,quote=True)}">
<link rel="canonical" href="{BASE}{path(slug)}"><meta name="theme-color" content="#243A32">
<meta property="og:type" content="website"><meta property="og:title" content="{escape(label,quote=True)} | Fabian Vroom"><meta property="og:description" content="{escape(description,quote=True)}"><meta property="og:url" content="{BASE}{path(slug)}">
{'<meta name="robots" content="noindex,follow">' if noindex else ''}
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; script-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'; object-src 'none'; connect-src 'self'">
<meta property="og:locale" content="nl_NL"><meta property="og:site_name" content="Fabian Vroom">
<meta property="og:image" content="{BASE}{share_path}"><meta property="og:image:alt" content="{escape(share_alt,quote=True)}"><meta property="og:image:width" content="{share_size[0]}"><meta property="og:image:height" content="{share_size[1]}"><meta name="twitter:card" content="{'summary' if slug=='fromu' else 'summary_large_image'}">
{schema}
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="stylesheet" href="{asset("platform.css")}"><link rel="icon" href="/assets/fv.svg" type="image/svg+xml">
{'<link rel="stylesheet" href="./reflectie.css">' + chr(10) if slug=='mifamiribuku' else ''}</head><body data-page="{slug or 'home'}"><a class="skip" href="#inhoud">Direct naar de inhoud</a>
<header><div class="bar wrap"><a class="brand" href="/"><img class="brand-portrait" src="/assets/fabian-vroom-portret.webp" width="38" height="38" alt=""> Fabian Vroom</a><button class="menu" type="button" aria-expanded="false" aria-controls="links" hidden>Menu</button><nav id="links" aria-label="Hoofdnavigatie">{nav}</nav></div></header><script src="{asset("menu.js")}"></script>
<main id="inhoud" tabindex="-1"><section class="hero"><div class="hero-inner wrap{' sub' if slug and not hero_art else ''}"><div><p class="eyebrow">{escape(tag)}</p><h1>{escape(title)}</h1><p>{escape(lead)}</p>{roles}{cta}</div>{hero_art}</div></section>{section}</main>
<footer class="bottom" id="contact"><div class="wrap"><p><strong>Fabian Vroom</strong><br>Paramaribo • Amsterdam</p><p><a href="/contact/">Contact en samenwerking</a></p></div></footer>
</body></html>
''',encoding='utf-8')
def grid(cards):return '<div class="grid">'+''.join(cards)+'</div>'
opening='<div class="grid themes" aria-label="Vier hoofdthema’s">'+''.join([
card('FROMU','Muziek','Onder de naam FROMU schrijf ik liedjes over geloof, liefde en heimwee naar Suriname.','/fromu/','Luister naar FROMU','♫',''),
card('Mi Famiri Buku','Wi Rutu, Wi Tori','Wie waren de mensen achter de namen in onze stamboom? Lees de familieverhalen en bekijk het openbare archief.','/mifamiribuku/','Ontdek Mi Famiri Buku','✦','green'),
card('Familiekring','Besloten voor familie','Log in om de stamboom en de familieprofielen te bekijken die met jou zijn gedeeld.','/familiekring/','Naar Familiekring','◎','sand'),
card('Maatschappij','Amsterdam Zuidoost','Wat speelt er in jouw buurt? Lees wat ik in de stadsdeelcommissie doe voor wonen, onderwijs en veiligheid.','/maatschappij/','Mijn inzet voor Zuidoost','+','')])+'</div>'
wrap('Paramaribo en Amsterdam','<section id="onderwerpen" aria-labelledby="werelden"><div class="intro"><p class="eyebrow">Muziek, familie en Zuidoost</p><h2 id="werelden">Wat mij bezighoudt</h2><p>Ik ben geboren in Paramaribo en woon in Amsterdam Zuidoost. Beide plekken komen terug in mijn muziek en in de verhalen die ik aan mijn zoon wil doorgeven.</p></div>'+opening+'</section>' , '', 'Fabian Vroom','PARAMARIBO • AMSTERDAM','Mijn roots. Mijn verhaal. Mijn bijdrage.')
wrap('Over mij','''<div class="about bio"><section class="reading">
<h2>Tussen Paramaribo en Zuidoost</h2>
<p>Ik ben geboren in Paramaribo en kwam in september 2002 naar Nederland. Nu woon ik met mijn gezin in Amsterdam Zuidoost. Dat is mijn thuis, maar het verlangen naar Suriname is nooit verdwenen. Daarover schreef ik <em>Een Dosis Suriname</em>. Onder de naam <a href="/fromu/">FROMU</a> deel ik mijn muziek. Schrijven doe ik voor mijn plezier. En elke week speel ik basketbal met vrienden.</p>
<h2>Een eigen plek is niet vanzelfsprekend</h2>
<p>In 2010 raakte ik mijn woning kwijt. Twee jaar lang sliep ik op banken bij anderen. Als het in de stadsdeelcommissie over wonen en bestaanszekerheid gaat, denk ik ook aan die tijd. Ik weet uit eigen ervaring hoe snel je de zekerheid van een eigen plek kunt verliezen.</p>
<p>Als trambestuurder bij GVB zie ik Amsterdam door de ogen van reizigers. Ik zie waar het goed gaat en waar mensen vastlopen. Die blik neem ik mee naar mijn werk als stadsdeelcommissielid namens BIJ1 in Zuidoost. Als ik een plan lees, wil ik weten: wie heeft hier straks iets aan, en wie nog steeds niet?</p>
<h2>De verhalen achter de namen</h2>
<p>Met <a href="/mifamiribuku/">Mi Famiri Buku</a> zoek ik uit waar mijn familie vandaan komt. Een naam in een stamboom zegt nog weinig over iemands leven. Juist die verhalen wil ik bewaren, zodat ik ze later aan mijn zoon kan vertellen.</p></section>
<aside class="card" data-tone="sand"><p class="eyebrow">Mijn tijdlijn</p><h2>Van daar naar hier</h2>
<ol class="timeline"><li><strong>1979 · Paramaribo</strong>Geboren in Suriname.</li><li><strong>2002 · Nederland</strong>Ik verhuis naar Nederland.</li><li><strong>2026 · Zuidoost</strong>Ik word lid van de stadsdeelcommissie.</li></ol><a class="action" href="/maatschappij/">Mijn werk in Zuidoost</a></aside></div>''','over-mij','Over mij','Paramaribo • Amsterdam','Trambestuurder bij GVB, familieman en stadsdeelcommissielid in Amsterdam Zuidoost.')
tracks=[
('Alles In Mij','0Qqn8uSjLWUZCSGk1wewQx','alles-in-mij','41y0aa4XfHk'),
('Bij U Hoef Ik Niet Sterk Te Zijn','44jyHwauKoHs1BiSMYdrrR','bij-u','bMuVjKJ1YMA'),
('Onze Vader, Mijn Herder','2N03JSBRKjVZRCixV4qHFS','onze-vader','caD4884JgqA'),
('Ik Loop Niet Alleen','0kkQbEDLcNCA8iI4bGnTbp','ik-loop','fWUhFLnntqA')]
trackcards=''.join(f'<article class="card"><img class="cover" src="/assets/{art}.webp" width="300" height="300" loading="lazy" alt=""><p class="eyebrow">Release · 2026</p><h3>{escape(name)}</h3><div class="buttons">{link("https://open.spotify.com/track/"+sid,"Luister naar "+name+" op Spotify")}<a class="action" href="https://www.youtube.com/watch?v={yid}" aria-label="Bekijk op YouTube: {escape(name)}">Bekijk op YouTube</a></div></article>' for name,sid,art,yid in tracks)
videos=grid([card('Suriname, mijn medicijn','Video','Een muzikale ode aan Suriname.','https://www.youtube.com/watch?v=8AWkbqavQt4','Bekijk Suriname, mijn medicijn'),card('More Than the Blessings','Video','Surinaamse gospel en dancehall.','https://www.youtube.com/watch?v=4Fp0vPYaqWQ','Bekijk More Than the Blessings')])
wrap('FROMU','''<nav class="section-index" aria-label="Op deze pagina"><ul><li><a href="#releases">Nummers</a></li><li><a href="#video">Video’s</a></li><li><a href="#dosis">Achter het nummer</a></li></ul></nav><section class="reading"><h2>Mijn muziek</h2><p>Muziek schrijven is mijn hobby. Ik schrijf in het Nederlands, Engels en Sranantongo. Soms past een verhaal in een rap, soms hoor ik er dancehall of soul bij.</p><div class="buttons">'''+link(SPOT,'Spotify','btn')+link(YT,'YouTube','btn')+link(TIK,'TikTok','btn')+'''</div></section><section class="story" aria-labelledby="dosis"><p class="eyebrow">Achter het nummer</p><h2 id="dosis">Een Dosis Suriname</h2><blockquote>Ik schreef ‘Een Dosis Suriname’ omdat, ondanks alle negatieve berichten over mijn geboorteland, het verlangen naar huis nooit is verdwenen. Suriname is niet perfect, maar het is mijn land, mijn roots en een stukje van mijn hart dat ik elke dag mis.</blockquote></section><section aria-labelledby="releases"><h2 class="intro" id="releases">Mijn nummers</h2><div class="grid release-grid">'''+trackcards+'''</div></section><section aria-labelledby="video"><h2 class="intro" id="video">Video’s</h2>'''+videos+'</section>' ,'fromu','FROMU','Uitgelicht · Alles In Mij','In mijn vrije tijd schrijf ik muziek. Ik deel mijn nummers onder de naam FROMU, uitgesproken als FROH-MOE.')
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
    <a class="action" href="/contact/#erfgoed-contact">Vraag naar het familieboek</a>
  </aside>
</section>
<section class="heritage-reflection" aria-labelledby="meer-dan-een-familienaam">
  <div class="heritage-reflection__body">
    <h2 id="meer-dan-een-familienaam">Meer dan een familienaam</h2>
    <p class="heritage-reflection__lead"><strong>Een andere achternaam sluit bloedverwantschap niet uit, en dezelfde achternaam bewijst bloedverwantschap niet.</strong></p>
    <p>Dezelfde achternaam in de Surinaamse slaventijd of bij de emancipatie van 1863 is geen bewijs van biologische verwantschap.</p>
    <p>Door de geschiedenis van slavernij, kolonisatie en migratie dragen wij namen die niet altijd rechtstreeks onze biologische verwantschap weerspiegelen.</p>
    <p>Dat maakt onze familienamen niet minder waardevol. Onze voorouders hebben deze namen gedragen, er betekenis aan gegeven en doorgegeven aan volgende generaties.</p>
    <p class="heritage-reflection__thought"><strong>Een familienaam vertelt een deel van onze geschiedenis, maar niet het volledige verhaal van onze afkomst.</strong></p>
    <p>Met Mi Famiri Buku zoek ik daarom verder dan namen alleen. Ik zoek naar de mensen achter die namen. Naar hun levens, hun verhalen, hun verbondenheid en hun nalatenschap.</p>
    <p>Ik wil ontdekken wat de geschiedenis heeft vastgelegd, maar ook terugvinden wat door de geschiedenis verloren is gegaan.</p>
    <p>Want onze identiteit begint niet bij een achternaam en eindigt daar ook niet.</p>
    <p class="heritage-reflection__motto"><span lang="srn">Wi Rutu, Wi Tori</span> — Onze wortels, ons verhaal.</p>
    <p class="heritage-reflection__signature">— Fabian Vroom</p>
  </div>
</section>
<section class="reading" aria-labelledby="bronnen">
  <p class="eyebrow">Genealogisch onderzoek</p>
  <h2 id="bronnen">Van familieverhaal naar archiefstuk</h2>
  <p>Een familienaam kan in twee akten anders gespeld zijn. Daarom vergelijk ik ook plaatsen, datums en de namen van getuigen. Wat ik nog niet kan bevestigen, blijft een open vraag.</p>
  <dl class="evidence-notes">
    <div><dt>Een index helpt zoeken</dt><dd>Ik gebruik een index om de akte te vinden. Waar mogelijk lees ik daarna de oorspronkelijke akte zelf, ook de kantmeldingen.</dd></div>
    <div><dt>Twee vermeldingen zijn niet altijd twee bronnen</dt><dd>Als beide uit dezelfde akte komen, tellen ze niet als onafhankelijk bewijs. Bij tegenstrijdigheid laat ik zien wat vaststaat en wat nog onzeker is.</dd></div>
  </dl>
  <details><summary>Bekijk de drie bronnen bij het Nationaal Archief</summary>
  <ul class="heritage-sources">
    <li><a href="https://www.nationaalarchief.nl/onderzoeken/zoekhulpen/suriname-slavenregisters-1816-1863">Surinaamse slavenregisters</a></li>
    <li><a href="https://www.nationaalarchief.nl/onderzoeken/zoekhulpen/suriname-en-de-nederlandse-antillen-vrijverklaarde-slaafgemaakten">emancipatie in 1863</a></li>
    <li><a href="https://www.nationaalarchief.nl/onderzoeken/index/nt00453">Surinaamse volkstelling van 1921</a></li>
  </ul></details>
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
    <a class="action" href="/familiekring/">Naar Familiekring</a>
  </article>
</section>
</div>'''
wrap('Mi Famiri Buku',heritage,'mifamiribuku','Mi Famiri Buku','Wi Rutu, Wi Tori','Surinaamse wortels, familieverhalen en onderzoek. Voor wie wil weten waar we vandaan komen.')
wrap('Familiekring','''<section class="reading" id="hulp"><h2>Hulp bij inloggen</h2>
<p>Vul je zescijferige pincode in op het inlogscherm. Begint de code met een nul? Vul die ook in.</p>
<details><summary>Ik gebruik een nieuw toestel</summary><p>Kies op het inlogscherm ‘Eerste keer op dit toestel?’ en volg de stappen.</p></details>
<details><summary>Ik ben mijn pincode kwijt of heb nog geen toegang</summary><p><a href="/contact/#erfgoed-contact">Neem contact op met de beheerder</a>. Stuur je pincode nooit mee.</p></details>
<details><summary>De knop opent het inlogscherm niet</summary><p>Gebruik dan <a href="'''+FAMILY_FALLBACK+'''">de bestaande inloglink</a>. Die komt bij dezelfde Familiekring uit. Deel nooit een pincode of activeringslink.</p></details>
<p><a class="action" href="/mifamiribuku/">Lees over Mi Famiri Buku</a></p></section>''' ,'familiekring','Familiekring','Besloten toegang','Bekijk als familielid de stamboom en de profielen die met jou zijn gedeeld.',noindex=True)
pol=grid([card('Wonen en veiligheid','In de buurt','Kun je betaalbaar in je eigen buurt blijven wonen? Voel je je veilig op weg naar huis? Dat zijn vragen die ik wil meenemen in de stadsdeelcommissie.',tone='green'),card('Onderwijs en sport','Opgroeien in Zuidoost','Ik wil dat kinderen in Zuidoost de kans krijgen om te leren en te sporten, ook als er thuis weinig geld is.',tone='sand')])
wrap('Maatschappij & Politiek','''<section id="themas"><div class="intro"><h2>Wat speelt er bij jou in de buurt?</h2><p>Ik hoor graag wat goed gaat en wat er anders moet. Vertel me om welke plek het gaat, wat je daar merkt en wat volgens jou zou helpen.</p></div>'''+pol+'''</section>
<section class="references"><h2>Volg het stadsdeelwerk</h2><p>Hier deel ik mijn eigen kijk op Zuidoost. De stadsdeelcommissie brengt bewonerssignalen onder de aandacht en adviseert het dagelijks bestuur en de stad. Een bespreking of toezegging betekent nog niet dat een maatregel is uitgevoerd.</p>'''+link('https://www.amsterdam.nl/wat-doet-de-stadsdeelcommissie','Wat doet de stadsdeelcommissie?')+link('https://amsterdam.raadsinformatie.nl/','Vergaderingen en openbare stukken')+link(BIJ,'BIJ1 Amsterdam')+link(CAMP,'Campagnearchief 2026')+'''</section>''','maatschappij','Maatschappij & Politiek','Amsterdam Zuidoost','Als stadsdeelcommissielid namens BIJ1 zet ik me in voor Amsterdam Zuidoost.')
wrap('Contact','<div class="grid">'+('<article class="card" data-tone="green" id="algemeen-contact"><p class="eyebrow">Algemeen</p><h2>Contact en samenwerking</h2><p>Heb je een vraag over mijn muziek of een idee voor een samenwerking? Ik hoor graag van je.</p><div class="buttons">'+contact_buttons+'</div></article>')+card('Vragen over stadsdeelwerk','Maatschappij & Politiek','Wil je iets in Zuidoost bespreken? Je vindt mijn contactgegevens bij de stadsdeelcommissie.',GEM,'Bekijk de officiële contactgegevens')+'</div><section class="reading heritage-contact" id="erfgoed-contact"><h2>Mi Famiri Buku</h2><p>Wil je een historische bron, familieverhaal of correctie doorgeven of iets vragen over het familieboek? Stuur me een bericht via WhatsApp of e-mail. Omschrijf eerst kort waar het over gaat. Stuur nog geen akten, identiteitsbewijzen of gegevens van levende familieleden. Deze site heeft geen formulier; met WhatsApp of e-mail open je je eigen app.</p>'+'<div class="buttons">'+contact_buttons+'</div></section>','contact','Contact','Fabian Vroom','Voor muziek, familieverhalen en vragen over Zuidoost.')
Path('robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+BASE+'/sitemap.xml\n')
Path('sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{path(r)}</loc></url>' for r in routes if r!='familiekring')+'</urlset>\n')
