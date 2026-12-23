"""Browser checks for the seven public routes. No external actions or sign-ins."""
import os, threading, functools, json
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
from urllib.parse import urlsplit
root=Path(__file__).resolve().parents[1]
routes=['/','/over-mij/','/fromu/','/mifamiribuku/','/familiekring/','/maatschappij/','/contact/']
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
 for width in map(int,os.getenv('WIDTHS','360,390,768,1440').split(',')):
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
   if ix in (3,4,5,6):
    assert p.evaluate('getComputedStyle(document.querySelector(".panel"),"::before").backgroundImage.includes("verhalen.webp")')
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
    assert p.locator('.item').count()==4
    for icon in p.locator('.item .symbol').all():
     assert icon.evaluate('e=>{e.scrollIntoView({block:"center"});let r=e.getBoundingClientRect();return document.elementFromPoint(r.x+5,r.y+5).closest("a")===e.closest("a")}')
   if ix==1:assert 'In 2010 raakte ik mijn woning kwijt' in p.locator('main').inner_text()
   if ix==2:
    assert p.locator('.art img').evaluate('e=>e.naturalWidth===1086&&e.naturalHeight===1448')
    assert p.locator('.cover').count()==4
    for service in ('open.spotify.com/track','youtube.com/watch'):
     assert p.locator('.release-grid a[href*="'+service+'"]').count()==4
   if ix==3:
    assert p.locator('.start a').first.get_attribute('href')=='https://mifamiribuku.fabianvroom.org/'
    assert p.locator('#meer-dan-een-familienaam').is_visible() and p.locator('.heritage-sources a').count()==3
    assert p.locator('#bijdragen a').get_attribute('href')=='../contact/#erfgoed-contact'
   if ix==4:assert p.locator('.start a').first.get_attribute('href')=='https://familiekring.fabianvroom.org/'
   if ix==6:
    for area in ['#algemeen-contact','#erfgoed-contact']:
     assert p.locator(area+' a.btn').evaluate_all('a=>a.map(e=>e.href)')==['https://wa.me/31619299232','mailto:fabianvroom@outlook.com']
   for s in p.locator('summary').all():
    s.click();assert s.evaluate('e=>e.parentElement.open');s.click()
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
