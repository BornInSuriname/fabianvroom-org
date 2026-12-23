import os, subprocess, time, urllib.request, json
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
base='http://127.0.0.1:8768'
routes=['/','/over-mij/','/fromu/','/mifamiribuku/','/familiekring/','/maatschappij/','/contact/']
srv=subprocess.Popen(['python3','-m','http.server','8768','--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
 for _ in range(30):
  try: urllib.request.urlopen(base,timeout=.2).close();break
  except OSError: time.sleep(.1)
 rows=[]
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
  for viewport in (360,768,1440):
   context=br.new_context(viewport={'width':viewport,'height':900})
   for p in routes:
    page=context.new_page(); outbound=[]; failures=[]; errors=[]
    page.on('request',lambda r: outbound.append(r.url) if not r.url.startswith(base) else None)
    page.on('response', lambda r: failures.append(r.url) if r.status>=400 else None)
    page.on('pageerror',lambda e: errors.append(str(e)))
    assert page.goto(base+p,wait_until='networkidle').status==200,p
    assert not page.locator('a[href*="github.com/"],a[href*="ai-automation-lab"]').count()
    assert "openbare projecten" not in page.locator("body").inner_text().lower()
    assert page.locator('meta[property="og:image"]').count()==1
    if p in ('/fromu/', '/familiekring/','/mifamiribuku/'):
     assert page.locator('.start a').first.bounding_box()['y'] < 680
    assert page.locator('h1').count()==1 and page.locator('main').count()==1,p
    assert page.locator('header nav a[aria-current=page]').count()==1,p
    assert page.locator('footer .wrap p').first.inner_text().splitlines()[-1]=='Paramaribo • Amsterdam',p
    assert page.locator('.brand').inner_text()=='Fabian Vroom',p
    assert page.locator('.brand-portrait').evaluate("async img=>{await img.decode(); return img.naturalWidth>80&&img.getBoundingClientRect().width===38&&img.alt===''}"),p
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(p,viewport)
    assert page.locator('link[rel=canonical]').get_attribute('href')=='https://fabianvroom.org'+p,p
    page.keyboard.press('Tab')
    assert page.evaluate("document.activeElement.getAttribute('href')")== '#inhoud'
    page.keyboard.press('Enter')
    assert page.evaluate('document.activeElement.id')=='inhoud'
    if p=='/fromu/':
     page.locator('footer').scroll_into_view_if_needed()
     for img in page.locator('.cover').all(): img.scroll_into_view_if_needed();img.evaluate('e=>e.decode()')
     assert page.locator('.cover').count()==4
    if p=='/':
     assert page.locator('h1').inner_text()=='Fabian Vroom'
     assert page.locator('.hero .eyebrow').text_content()=='PARAMARIBO • AMSTERDAM'
     assert page.locator('.hero p:not(.eyebrow)').first.inner_text()=='Mijn roots. Mijn verhaal. Mijn bijdrage.'
     assert page.locator('.themes article h3').all_text_contents()==['FROMU','Mi Famiri Buku','Familiekring','Maatschappij']
     if viewport <= 1120:
      menu=page.locator('.menu')
      assert not page.locator('header nav').is_visible()
      menu.focus()
      page.keyboard.press('Enter')
      assert menu.get_attribute('aria-expanded')=='true'
     assert page.get_by_role('navigation',name='Hoofdnavigatie').get_by_role('link',name='Familiekring',exact=True).is_visible()
     if viewport <= 1120:
      page.keyboard.press('Tab')
      assert page.evaluate("document.activeElement.matches('nav a:focus-visible')")
      page.keyboard.press('Escape')
      assert menu.evaluate('el=>el===document.activeElement') and not page.locator('header nav').is_visible()
      menu.click()
      page.locator('h1').click()
      assert not page.locator('header nav').is_visible()
     page.emulate_media(reduced_motion='reduce')
     assert page.evaluate("document.getAnimations().length===0")
     for icon in page.locator('.themes .icon').all():
      assert icon.evaluate('''e => {
       e.scrollIntoView({block:"center", behavior:"instant"})
       const r = e.getBoundingClientRect()
       return document.elementFromPoint(r.x+r.width/2,r.y+r.height/2).closest("a") === e.closest("article").querySelector("a")
      }''')
    if p=='/over-mij/':
     assert 'In 2010 raakte ik mijn woning kwijt' in page.locator('main').inner_text()
    if p=='/mifamiribuku/':
     assert page.locator('.start a').first.get_attribute('href')=='https://mifamiribuku.fabianvroom.org/'
     assert page.locator('#meer-dan-een-familienaam').is_visible()
     assert page.locator('.emblem-stage img').evaluate('e=>e.getBoundingClientRect().right<=e.parentElement.getBoundingClientRect().right')
     assert page.locator('main a.btn').get_attribute('href')=='../familiekring/'
     assert page.locator('#bijdragen a').get_attribute('href')=='../contact/#erfgoed-contact'
     page.locator('.heritage-emblem').evaluate('e=>e.decode()')
     assert page.locator('.heritage-sources a').count()==3
     assert page.locator('a[href*="/persoon/"], a[href*="workers.dev"]').count()==0
    if p=='/contact/':
     for contact_section in ('#algemeen-contact','#erfgoed-contact'):
      assert page.locator(contact_section+' a.btn').all_text_contents()==['Contact via WhatsApp','Stuur een e-mail']
      assert page.locator(contact_section+' a.btn').evaluate_all('(links)=>links.map(a=>a.getAttribute("href"))')==['https://wa.me/31619299232','mailto:fabianvroom@outlook.com']
     assert page.locator('a[href*="amsterdam.nl/samenstelling-stadsdeelcommissie-zuidoost"]').count()==1
     assert page.locator('main a[href="https://wa.me/31619299232"]').count()==2
     assert page.locator('main a[href*=linkedin]').count()==0
    if p=='/familiekring/':
     assert page.locator('main a.btn').get_attribute('href')=='https://familiekring.fabianvroom.org/'
    assert not (outbound or failures or errors),(outbound,failures,errors)
    if p=='/' and viewport in (360,1440):
     page.evaluate('document.activeElement.blur();window.scrollTo(0,0)')
     page.screenshot(path=f'/tmp/fv2-{viewport}.png',full_page=True)
    axe_path=os.environ.get('AXE_PATH')
    if axe_path:
     page.evaluate(Path(axe_path).read_text())
     result=page.evaluate("async ()=>await axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}})")
     assert not result['violations'], [(v['id'],[n['target'] for n in v['nodes']]) for v in result['violations']]
    rows.append({'viewport':viewport,'route':p,'axe':bool(axe_path),'ok':True});page.close()
   context.close()
  br.close()
 print(json.dumps(rows,ensure_ascii=False))
finally:srv.terminate();srv.wait()
