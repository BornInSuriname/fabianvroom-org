from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=(Path(__file__).parent/'site') if (Path(__file__).parent/'site'/'index.html').exists() else Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
 br=pw.chromium.launch(executable_path=__import__('os').environ.get('CHROMIUM','/tmp/chromium'),args=['--no-sandbox'])
 for prefix,host in [('', 'fabianvroom.org'),('/fabianvroom-org','borninsuriname.github.io')]:
  c=br.new_context()
  def serve(r):
   from urllib.parse import urlsplit
   u=urlsplit(r.request.url)
   if u.hostname!=host:
    return r.fulfill(status=200,body='redirect destination')
   path=u.path.removeprefix(prefix)
   file=ROOT/path.lstrip('/')
   if file.is_dir():file=file/'index.html'
   status=200
   if not file.exists():file=ROOT/'404.html';status=404
   ext={'.js':'application/javascript','.html':'text/html','.css':'text/css','.svg':'image/svg+xml','.webp':'image/webp','.woff2':'font/woff2'}
   r.fulfill(status=status,content_type=ext[file.suffix],body=file.read_bytes())
  c.route('**/*',serve)
  p=c.new_page()
  for origin, target in [('/zoeken/?familie=voorbeeld#formulier','/zoeken?familie=voorbeeld#formulier'),('/stamboom/','/stamboom'),('/tijdlijn/','/tijdlijn'),('/onderzoek/','/onderzoek'),('/persoon/p-c15ccb49378f?voorbeeld=1#test','/persoon/p-c15ccb49378f?voorbeeld=1#test')]:
   dest='https://mifamiribuku.fabianvroom.org'+target
   p.goto('https://'+host+prefix+origin)
   p.wait_for_url(dest)
   assert p.url==dest,p.url
  p.goto('https://'+host+prefix+'/niet-bestaand/')
  assert p.url=='https://'+host+prefix+'/niet-bestaand/'
  p.goto('https://'+host+prefix+'/')
  p.get_by_role('navigation',name='Hoofdnavigatie').get_by_role('link',name='FROMU',exact=True).click()
  assert p.url=='https://'+host+prefix+'/fromu/'
  assert p.locator('h1').inner_text()=='FROMU.'
  assert p.evaluate("getComputedStyle(document.body).backgroundColor")=='rgb(13, 13, 12)'
  c.close()
 print('14 checks geslaagd: vijf archiefroutes, een 404 en navigatie+CSS op apex en GitHub-prefix.')
