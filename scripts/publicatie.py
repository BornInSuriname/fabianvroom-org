"""Public copy, structured data and editorial controls for the seven public pages."""
from html import escape, unescape
from pathlib import Path
import json, re
ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://fabianvroom.org'
NAMES = {'home':'Start','over-mij':'Over mij','stamboom':'Stamboom','fromu':'FROMU','maatschappij':'Zuidoost','verhalen':'Verhalen','contact':'Contact'}
FIELDS = {'titel':('Paginatitel',90), 'omschrijving':('Beschrijving voor zoekmachines',200), 'inleiding':('Inleiding',450)}
IMAGES = {
    'steden':([480,840,1536], '(max-width: 900px) min(88vw, 520px), min(42vw, 605px)'),
    'fabian-743b3002c8':([240,480,1254], '(max-width: 900px) min(33vw, 200px), min(19.5vw, 282px)'),
    'paramaribo-zuidoost-af28fd05cd':([360,640,1024], '(max-width: 740px) min(71vw, 310px), min(39vw, 570px)'),
    'fromu-hd':([480,816,1086], '(max-width: 740px) 100vw, min(50vw, 708px)')
}
def tracks():
    source=(ROOT/'scripts/templates/fromu.html').read_text(encoding='utf-8')
    result={}
    for tag in re.findall(r'<article\b[^>]*data-catalogue=.*?</article>',source,re.S):
        track=re.search(r'class="nummerlink" href="#([a-z0-9-]+)"',tag)
        name=re.search(r'<h3>([^<]+)</h3>',tag)
        if not track or not name or track[1] in result or 'id="'+track[1]+'"' not in tag:
            raise ValueError('Controleer de unieke deellink en titel van elk nummer.')
        result[track[1]]=unescape(name[1])
    return result
TRACKS=tracks()
def checked(data):
    if not isinstance(data,dict) or set(data)!={'versie','startnummer','paginas'} or data['versie']!=6 or data['startnummer'] not in TRACKS:
        raise ValueError('Onbekende versie of ongeldig startnummer')
    if set(data['paginas'])!=set(NAMES): raise ValueError('Onverwachte paginaselectie')
    titles=set()
    for name,row in data['paginas'].items():
        if set(row)!=set(FIELDS): raise ValueError('Onbekend veld')
        for field,text in row.items():
            if not isinstance(text,str) or not text.strip() or len(text)>FIELDS[field][1] or re.search(r'[<>\x00-\x1f]|@@',text):
                raise ValueError('Ongeldige tekst in '+name+' / '+field)
            row[field]=text.strip()
        if row['titel'].casefold() in titles:raise ValueError('Dubbele titel')
        titles.add(row['titel'].casefold())
    return data
COPY=checked(json.loads((ROOT/'scripts/redactie.json').read_text(encoding='utf-8')))
def url_for(slug):
    return '/' if slug=='home' else '/'+slug+'/'
def graph(slug,row):
    url=SITE+url_for(slug)
    author={'@type':'Person','@id':SITE+'/#fabian','name':'Fabian Vroom','alternateName':'FROMU','url':SITE+'/',
            'sameAs':['https://open.spotify.com/artist/5mSbaJEE18XgHTsqCXowx8','https://www.youtube.com/@iamfabianvroom','https://www.tiktok.com/@iamfromu']}
    site={'@type':'WebSite','@id':SITE+'/#site','url':SITE+'/','name':'Fabian Vroom','inLanguage':'nl-NL','publisher':{'@id':author['@id']}}
    kind={'home':'WebPage','over-mij':'ProfilePage','contact':'ContactPage'}.get(slug,'CollectionPage')
    page={'@type':kind,'@id':url+'#pagina','url':url,'name':row['titel'],'description':row['omschrijving'],
          'author':{'@id':author['@id']},'isPartOf':{'@id':site['@id']},'inLanguage':'nl-NL'}
    nodes=[site,author,page]
    if slug=='over-mij':page['mainEntity']={'@id':author['@id']}
    if slug=='fromu':
        page['mainEntity']={'@type':'ItemList','numberOfItems':len(TRACKS),'itemListElement':[
            {'@type':'ListItem','position':i,'item':{'@type':'MusicRecording','name':name,'url':url+'#'+key,'byArtist':{'@id':author['@id']}}}
            for i,(key,name) in enumerate(TRACKS.items(),1)]}
    payload=json.dumps({'@context':'https://schema.org','@graph':nodes},ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    return '<script type="application/ld+json">'+payload+'</script>'
def responsive(html,slug,prefix):
    for name,(widths,size) in IMAGES.items():
        attr='src="/assets/'+name+'.webp"'
        if attr not in html: continue
        if slug=='verhalen':size='(max-width: 900px) 89vw, min(44vw, 640px)'
        srcs=[]
        for width in widths:
            asset='assets/'+name+('-'+str(width) if width!=widths[-1] else '')+'.webp'
            if not (ROOT/asset).is_file():raise FileNotFoundError(asset)
            srcs.append(prefix+asset+' '+str(width)+'w')
        html=html.replace(attr,attr+' srcset="'+', '.join(srcs)+'" sizes="'+size+'"')
    return html
def editor(main):
    sections=[]; nav=[]; links=[]
    repo='https://github.com/BornInSuriname/fabianvroom-org/blob/release/fabianvroom-org-2.0/scripts/templates/'
    for slug,name in NAMES.items():
        nav.append(f'<option value="{slug}">{name}</option>')
        links.append(f'<li><a href="{url_for(slug)}">{name} bekijken</a> <a href="{repo}{slug}.html" rel="noreferrer">Bron van {name}</a></li>')
        fields=[]
        for key,(label,limit) in FIELDS.items():
            value=escape(COPY['paginas'][slug][key])
            uid=f'edit-{slug}-{key}'
            rows=2 if key=='titel' else 4
            fields.append(f'<label for="{uid}">{label}</label><textarea rows="{rows}" maxlength="{limit}" data-veld="{key}" id="{uid}" required autocomplete="off" spellcheck="false">{value}</textarea>')
        sections.append(f'<div hidden data-pagina="{slug}">'+''.join(fields)+'</div>')
    tracks=''.join('<option value="'+key+'"'+(' selected' if key==COPY['startnummer'] else '')+'>'+escape(title)+'</option>' for key,title in TRACKS.items())
    return main.replace('@@PAGINAS@@',''.join(nav)).replace('@@BRONNEN@@',''.join(links)).replace('@@VELDEN@@',''.join(sections)).replace('@@NUMMERS@@',tracks)
def render(head,main,slug,prefix):
    head+='<meta name="generator" content="FabianVroom.org 6.0">\n'
    if slug=='beheer': return head,editor(main)
    if slug not in NAMES:return head,main
    row=COPY['paginas'][slug]
    head=head.replace('@@TITEL@@',escape(row['titel'])).replace('@@OMSCHRIJVING@@',escape(row['omschrijving'])).replace('@@SCHEMA@@',graph(slug,row))
    main=main.replace('@@INLEIDING@@',escape(row['inleiding']))
    key=COPY['startnummer']
    main=main.replace('@@TRACK@@',key).replace('@@NUMMER@@',escape(TRACKS[key]))
    return head,responsive(main,slug,prefix)
