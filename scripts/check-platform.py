"""Browser checks for the nine routes. No external actions or sign-ins."""
import os, threading, functools, json
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
from urllib.parse import urlsplit
root=Path(__file__).resolve().parents[1]
routes=['/','/over-mij/','/fromu/','/stamboom/','/maatschappij/','/contact/','/verhalen/','/toegang/','/beheer/']
live=os.environ.get('LIVE')=='1'
origin='https://fabianvroom.org'
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
if not live:
 server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(root)))
 threading.Thread(target=server.serve_forever,daemon=True).start()
base=origin if live else 'http://127.0.0.1:'+str(server.server_port)
axe=os.getenv('AXE_PATH')
issues=[]
with sync_playwright() as pw:
 opts={}
 if live and os.getenv('HTTPS_PROXY'):opts['proxy']={'server':os.environ['HTTPS_PROXY']}
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'],**opts)
 for width in map(int,os.getenv('WIDTHS','320,360,390,768,1440').split(',')):
  c=b.new_context(viewport={'width':width,'height':900},ignore_https_errors=live and os.getenv('PROXY_TLS')=='1',reduced_motion='reduce',is_mobile=width<500,has_touch=width<500)
  for ix,path in enumerate(routes):
   p=c.new_page();p.set_default_timeout(6000)
   errors=[]
   p.on('pageerror',lambda e:errors.append(str(e)))
   p.on('response',lambda r:errors.append(r.url) if r.status>=400 else None)
   p.on('request',lambda r:errors.append(r.url) if not r.url.startswith(base+'/') else None)
   p.on('requestfailed',lambda r:errors.append(r.url))
   u=base+path+os.getenv('QUERY','')
   assert p.goto(u,timeout=45000).status==200,u
   p.evaluate('async()=>{await document.fonts.ready;await Promise.all([...document.images].map(e=>{e.loading="eager";return e.decode()}))}')
   assert p.locator('h1').count()==p.locator('main').count()==p.locator('header a[aria-current=page]').count()==1
   assert p.locator('link[rel=canonical]').get_attribute('href')==origin+path
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),(path,width)
   assert p.evaluate('document.fonts.check("17px DM Sans")')
   assert p.locator('header nav').is_visible()==(width>1040)
   assert p.evaluate("!document.getAnimations().length")
   if ix in (4,5):
    expected='bijlmer-arena-hoekenrode-b153da5633.webp' if path=='/maatschappij/' else 'verhalen.webp'
    assert p.evaluate('file=>getComputedStyle(document.querySelector(".panel"),"::before").backgroundImage.includes(file)',expected)
    if path=='/maatschappij/':
     assert p.evaluate("""async file=>{const img=new Image();img.src='../assets/'+file;await img.decode();return img.naturalWidth===1120 && img.naturalHeight===630}""",expected)
   if os.getenv('CAPTURE') and width in (390,1440):
    p.screenshot(path=os.environ['CAPTURE']+'/'+str(width)+'-'+str(ix)+'.png',full_page=True)
   p.keyboard.press('Tab');assert p.evaluate('document.activeElement.matches(".skip:focus-visible")')
   p.keyboard.press('Enter');assert p.evaluate('document.activeElement.id')=='inhoud'
   p.evaluate('scrollTo(0,0)')
   if width<=1040:
    m=p.locator('.menu');n=p.locator('nav')
    m.focus();p.keyboard.press('Enter');assert n.is_visible()
    p.keyboard.press('Tab');assert p.evaluate('document.activeElement.matches("nav a:focus-visible")')
    p.keyboard.press('Escape');assert m.evaluate('e=>e===document.activeElement') and not n.is_visible()
    m.click();p.mouse.click(4,170);assert not n.is_visible()
   if ix==0:
    assert p.locator('.today a').count()==3
    assert p.locator('.vista img').count()==2
   if ix==1:assert p.locator('.life summary').count()==5
   if ix==2:
    assert p.locator('[data-catalogue]').count()==23
    assert p.locator('.cover').count()==4
    assert not p.locator('#speler iframe').count()
   if ix==3:
    assert p.locator('.start a').first.get_attribute('href')=='../toegang/'
    assert p.locator('#meer-dan-een-familienaam').is_visible() and p.locator('.heritage-sources a').count()==3
    p.frame_locator('#historische-waaier').locator('#wheel g[aria-label="Startpunt"]').wait_for(state='visible',timeout=20000)
   if ix==4:assert p.locator('#zo-open').is_visible()
   if ix==6:assert p.locator('.journal article').count()==4
   if ix==7:
    assert not p.locator('iframe,input[type=file]').count()
    assert p.locator('#inloggen').get_attribute('href').startswith('https://script.google.com/macros/s/')
    assert p.locator('#inloggen').is_visible()
    assert p.locator('a[href="../beheer/"]').is_visible()
   if ix==8:
    assert not p.locator('iframe,input').count()
    assert p.locator('#beheer-open').is_visible()
    assert p.locator('#beheer-open').get_attribute('href').startswith('https://script.google.com/macros/s/')
   if ix==5:
    for area in ['#algemeen-contact','#erfgoed-contact']:
     assert p.locator(area+' a.btn').evaluate_all('a=>a.map(e=>e.href)')==['https://wa.me/31619299232','mailto:fabianvroom@outlook.com']
   for s in p.locator('summary').all():
    before=s.evaluate('e=>e.parentElement.open');s.click();assert s.evaluate('e=>e.parentElement.open')!=before;s.click();assert s.evaluate('e=>e.parentElement.open')==before
   if axe:
    p.evaluate(Path(axe).read_text())
    violations=p.evaluate("async()=> (await axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}})).violations.map(v=>[v.id,v.nodes.map(n=>[n.target,n.failureSummary])])")
    if violations:issues.append((width,path,violations));print('AXE',path,violations,flush=True)
   assert not errors,errors
   print(width,path,'checked',flush=True)
   p.close()
  c.close()
 b.close()
if not live:server.shutdown()
assert not issues,len(issues)
