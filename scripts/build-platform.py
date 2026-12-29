"""Generate static pages. Keep the private atlas and credentials outside this repository."""
from pathlib import Path
import hashlib,re
root=Path(__file__).resolve().parents[1]
templates=root/'scripts/templates'
routes=('home','over-mij','fromu','stamboom','maatschappij','contact','verhalen','toegang','beheer')
def version(file):
 return '/'+file+'?v='+hashlib.sha256((root/file).read_bytes()).hexdigest()[:10]
def page(slug):
 route='' if slug=='home' else slug
 url='/'+(route+'/' if route else '')
 prefix='../' if route else './'
 header=(templates/'header.html').read_text()
 if route=='':header=header.replace('<a href="/">Home','<a aria-current="page" href="/">Home')
 else:header=header.replace('href="'+('/stamboom/' if slug in ('toegang','beheer') else url)+'"','aria-current="page" href="'+('/stamboom/' if slug in ('toegang','beheer') else url)+'"',1)
 footer=(templates/'footer.html').read_text()
 head,main=(templates/(slug+'.html')).read_text().split('<!-- page -->')
 if slug=='home':
  for token,source,pattern in [('NUMMER','fromu',r'<article data-catalogue="YouTube [^"]*">.*?<h3>([^<]+)</h3>'),('DOSSIER','maatschappij',r'class="zo-dossier".*?<h3>([^<]+)</h3>'),('VERHAAL','verhalen',r'<article id="rode-draad">.*?<h2>([^<]+)</h2>')]:
   title=re.search(pattern,(templates/(source+'.html')).read_text(),re.S)[1]
   main=main.replace('@@'+token+'@@',title)
 theme='dark' if slug=='fromu' else 'light'
 module={'maatschappij':'zuidoost','fromu':'muziek'}.get(slug)
 for css in ['studio','vijf']+([module] if module in ['muziek','zuidoost'] else []):
  head+=f'<link rel="stylesheet" href="{version("assets/"+css+".css")}">\n'
 if module:head+=f'<script defer src="{version("assets/"+module+".js")}"></script>\n'
 if slug=='over-mij':
  head+=f'<link rel="stylesheet" href="{version("assets/over-mij.css")}">\n'
 if slug=='stamboom':
  head=head.replace('/stamboom/boom.css',version('stamboom/boom.css'))
  main=main.replace('/stamboom/waaier.html',version('stamboom/waaier.html'))
 html=head+f'''<link rel="icon" href="/assets/fv.svg" type="image/svg+xml">
</head><body data-page="{slug}" class="{theme}">
<a class="skip" href="#inhoud">Direct naar de inhoud</a>
<div class="wrap">{header}<script src="{version('assets/navigation.js')}"></script>
<div id="inhoud" tabindex="-1">{main}</div>{footer}</div></body></html>
'''
 html=re.sub(r'(href|src)="/(?!/)',lambda m:m[1]+'="'+prefix,html)
 (root/route).mkdir(exist_ok=True)
 (root/route/'index.html').write_text(html,encoding='utf-8')
for slug in routes:page(slug)
# Mi Famiri Buku heeft een eigen startpagina. Laat die bij het bouwen intact.
for alias,dest in [('familiekring','toegang')]:
 folder=root/alias
 folder.mkdir(exist_ok=True)
 (folder/'index.html').write_text(f"""<!doctype html><html lang="nl"><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; base-uri 'none'; form-action 'none'; object-src 'none'"><title>Stamboom | Fabian Vroom</title><meta name="robots" content="noindex"><meta name="referrer" content="no-referrer"><meta http-equiv="refresh" content="0;url=../{dest}/"><a href="../{dest}/">Naar de stamboom</a></html>""")
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>https://fabianvroom.org/'+('' if s=='home' else s+'/')+'</loc></url>' for s in routes if s not in ('toegang','beheer'))+'</urlset>')
