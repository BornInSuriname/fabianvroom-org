"""Offline release assertions, no outbound requests or real family records."""
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as ET
import re
class Page(HTMLParser):
    def __init__(self,text):
        super().__init__();self.tags=[];self.feed(text)
    def handle_starttag(self,tag,attrs):self.tags.append((tag,dict(attrs)))
    def values(self,tag,key):return [a[key] for t,a in self.tags if t==tag and key in a]
    def meta(self,key,v):return [a.get('content') for t,a in self.tags if t=='meta' and a.get(key)==v]
routes=['','over-mij','fromu','mifamiribuku','familiekring','maatschappij','contact']
origin='https://fabianvroom.org'
url=lambda p:f'{origin}/'+(p+'/' if p else '')
def no_private(html):
    p=Page(html)
    assert not any(t in {'iframe','form','embed','object'} for t,a in p.tags)
    assert not any(re.search(r'(?:/persoon/|\.ged(?:[?#]|$)|/api/(?:owner|session|content)|https://github\.com/)',x,re.I)
                   for t,k in [('a','href'),('img','src'),('script','src')] for x in p.values(t,k))
    assert not any(x.startswith(('http://','https://','//')) for t,k in [('img','src'),('script','src'),('link','href')]
                   for x in p.values(t,k) if not x.startswith(origin+'/'))
for slug in routes:
    html=(Path(slug)/'index.html').read_text(); p=Page(html);no_private(html)
    assert sum(1 for t,a in p.tags if t=='h1')==1,slug
    assert [a['href'] for t,a in p.tags if t=='link' and a.get('rel')=='canonical']==[url(slug)],slug
    assert p.meta('property','og:url')==[url(slug)],slug
    w,h=(300,300) if slug=='fromu' else (1200,630)
    assert p.meta('property','og:image:width')==[str(w)] and p.meta('property','og:image:height')==[str(h)],slug
    assert p.meta('name','robots')==(['noindex,follow'] if slug=='familiekring' else []),slug
    csp=p.meta("http-equiv","Content-Security-Policy")
    assert len(csp)==1 and "form-action 'none'" in csp[0] and "default-src 'none'" in csp[0] and csp[0].split(";")[-1].strip()=="connect-src 'self'",slug
portal=Page(Path('familiekring/index.html').read_text())
assert {'https://familiekring.fabianvroom.org/','https://familiekring-productie.fvroom.workers.dev/'} <= set(portal.values('a','href'))
xml=ET.parse('sitemap.xml')
assert {x.text for x in xml.iter() if x.tag.endswith('}loc')} == {url(r) for r in routes if r!='familiekring'}
assert f'Sitemap: {origin}/sitemap.xml' in Path('robots.txt').read_text()
for bad in ('<a href="/persoon/demo">fictief</a>','<img src="https://invalid.example/x.jpg">','<form method="post"></form>','<script src="/private/test.ged"></script>'):
    try:no_private(bad)
    except AssertionError:pass
    else:raise AssertionError(bad)
print('7 routes, social metadata, canonical/privacy, sitemap, verified portal hrefs and 4 negative fixtures: PASS')
