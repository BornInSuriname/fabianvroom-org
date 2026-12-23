"""Generate seven static pages using only the Python standard library."""
from pathlib import Path
import hashlib
import re

root = Path(__file__).resolve().parents[1]
templates = root / 'scripts/templates'
routes = ('home','over-mij','fromu','mifamiribuku','familiekring','maatschappij','contact')
def asset(name):
    version = hashlib.sha256((root / 'assets' / name).read_bytes()).hexdigest()[:10]
    return '/assets/' + name + '?v=' + version

def page(slug):
    route = '' if slug == 'home' else slug
    url = '/' + (route + '/' if route else '')
    prefix = '../' if route else './'
    header = (templates / 'header.html').read_text()
    header = header.replace('href="'+url+'"','aria-current="page" href="'+url+'"',1)
    footer = (templates / 'footer.html').read_text()
    head, main = (templates / (slug+'.html')).read_text().split('<!-- page -->')
    theme = 'dark' if slug == 'fromu' else 'light'
    html = head + f'''<link rel="stylesheet" href="{asset('studio.css')}">
<link rel="icon" href="/assets/fv.svg" type="image/svg+xml">
</head><body data-page="{slug}" class="{theme}">
<a class="skip" href="#inhoud">Direct naar de inhoud</a>
<div class="wrap">{header}<script src="{asset('navigation.js')}"></script>
<div id="inhoud" tabindex="-1">{main}</div>{footer}</div></body></html>
'''
    html = re.sub(r'(href|src)="/(?!/)', lambda m: m[1]+'="'+prefix, html)
    (root / route / 'index.html').write_text(html,encoding='utf-8')

for slug in routes:
    page(slug)
