"""Public static candidate only. Use with scripts/test-v6.py and CHROMIUM.
No remote traffic, sign-in or production family data. No screenshots or page text in logs.
"""
import functools
import hashlib
import json
import os
import re
import threading
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
ROUTES = ('/', '/over-mij/', '/fromu/', '/stamboom/', '/maatschappij/',
          '/contact/', '/verhalen/', '/toegang/', '/beheer/', '/mifamiribuku/#stamboom')
FEATURED = json.loads((ROOT/'scripts/redactie.json').read_text(encoding='utf-8'))['startnummer']
WIDTHS = (320, 360, 390, 768, 1440)
# The masked start is excluded. Four on each side with one shared record.
DEMO = [
    dict(n='Test ' + str(i), a=a, b='', d='', bp='', dp='', links=[],
         rel=[], l={'ouder': []}, status='Bevestigd' if i else '')
    for i, a in enumerate(([1], [2], [3], [4], [5], [6], [7], [8, 12]))
]
# Keep the real display helpers. Substitute only the remote data loader.
HELPERS, delimiter, _ = (ROOT / 'stamboom/historie.js').read_text(encoding='utf-8').partition('const geschiedenis=')
assert delimiter and 'fetch(' not in HELPERS and 'schotsePlaats' in HELPERS and 'bewijsVoorBand' in HELPERS


def synthetic_history(state):
    rows = DEMO
    if state.get('masked'):
        rows = [{'a':[6], 'n':'Privé'} if p['a']==[6] else p for p in DEMO]
    elif state.get('different'):
        rows = [dict(p,n='Test 9') if p['n']=='Test 7' else p for p in DEMO]
    return HELPERS + 'const geschiedenis=Promise.resolve(' + json.dumps(rows) + ');'

def compact(obj):
    return json.dumps(obj, separators=(',', ':'))

SAMPLE_CODE = hashlib.sha256(compact(sorted(
    compact([r['n'], '', '']) for r in DEMO if r['status']
)).encode()).hexdigest()[:12]


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def extra(page, path, width, check):
    """Optional independent SEO and beheer checks. Do not follow external links."""
    base = 'https://fabianvroom.org'
    check(page.locator('link[rel=canonical]').get_attribute('href') == base + path,'canonical')
    check(page.locator('meta[name=generator]').get_attribute('content').endswith('6.0'),'version')
    if path not in ('/beheer/','/toegang/'):
        schema=json.loads(page.locator('script[type="application/ld+json"]').text_content())['@graph'][-1]
        check(schema['url']==base+path and schema['name']==page.title(),'structured-title')
        check(schema['description']==page.locator('meta[name=description]').get_attribute('content'),'structured-description')
        if path=='/fromu/':
            check(len(schema['mainEntity']['itemListElement'])==23,'structured-songs')
        if path=='/':
            check(page.locator('.today a').nth(1).get_attribute('href').endswith('/fromu/#'+FEATURED),'start-song')
            check(page.locator('.vista img[srcset]').count()==2,'image-candidates')
            size=page.evaluate("() => performance.getEntriesByType('resource').filter(x=>x.initiatorType==='img').reduce((n,x)=>n+x.encodedBodySize,0)")
            print('HOME_IMAGE_BYTES',width,size,'DPR',page.evaluate('devicePixelRatio'),flush=True)
            if width<400:check(0<size<200000,'mobile-image-budget')
        if path=='/stamboom/':
            check(page.locator('.treehead h1 em').evaluate("e=>getComputedStyle(e).display==='inline'"),'single-line-period')
    else:
        check('noindex' in page.locator('meta[name=robots]').get_attribute('content'),'no-index')
        check(page.locator('meta[name=referrer]').get_attribute('content')=='no-referrer','no-refer')
        check(not page.locator('input,iframe,form').count(),'no-login-fields')
    if path=='/beheer/':
        check(page.locator('#beheer-open').is_visible(),'owner-existing')
        check(page.locator('#kies-pagina option').count()==7 and page.locator('#kies-nummer option').count()==23,'editor-scope')
        check(page.locator('#bewaar').is_disabled(),'editor-initial')
        for slug in ['home','over-mij','stamboom','fromu','maatschappij','verhalen','contact']:
            page.select_option('#kies-pagina',slug)
            check(page.locator('textarea:visible').count()==3,'editor-fields')
            check(page.locator('#proeftitel').text_content()==page.locator('#edit-'+slug+'-titel').input_value(),'editor-preview')
        title = page.locator('#edit-contact-titel')
        initial=title.input_value()
        title.fill('<b>Test</b>')
        page.locator('#bewaar').click()
        check(title.get_attribute('aria-invalid')=='true' and not page.locator('#proeftitel b').count(),'reject-markup')
        page.locator('#herstel').click()
        check(title.input_value()==initial and page.locator('#bewaar').is_disabled(),'editor-reset')
        title.fill('Voorbeeld 6')
        page.select_option('#kies-nummer','alles-in-mij')
        with page.expect_download() as e:
            page.locator('#bewaar').click()
        raw=e.value.path().read_text(encoding='utf-8')
        data=json.loads(raw)
        check(data['versie']==6 and data['paginas']['contact']['titel']=='Voorbeeld 6' and data['startnummer']=='alles-in-mij','editor-export')
        check(len(data['paginas'])==7 and 'https://' not in raw and 'mailto:' not in raw,'export-scope')
        check(page.evaluate('localStorage.length + sessionStorage.length')==0,'editor-no-storage')
        page.reload()
        check(page.locator('#edit-contact-titel').input_value()==initial,'editor-does-not-publish')


def overview(p, width, check):
    p.evaluate("() => {for (const img of document.images) img.loading = 'eager'}")
    p.wait_for_function("() => [...document.images].every(i => i.complete)")
    check(p.evaluate("""async () => {
        await document.fonts.ready;
        const decoded = await Promise.all([...document.images].map(async img => {
            try { await img.decode(); return !!img.naturalWidth && img.hasAttribute('alt') }
            catch { return false }
        }));
        return decoded.every(Boolean)
    }"""), 'image-decode-alt')
    check(p.locator('main').count() == p.locator('h1').count() == 1, 'main-h1')
    check(p.locator('main h1').is_visible(), 'h1-visible')
    check(p.evaluate("""() => {
        let last = 0;
        return [...document.querySelectorAll('main :is(h1,h2,h3,h4,h5,h6)')]
          .filter(h => !h.closest('[hidden]')).every(h => {
            const n = Number(h.tagName[1]);
            const ok = n <= last + 1 && h.textContent.trim().length > 0;
            last = n;
            return ok
        });
    }"""), 'heading-level')
    check(p.locator('header a[aria-current="page"]').count() == 1, 'navigation-current')
    check(p.evaluate('document.documentElement.clientWidth') == width, 'layout-viewport')


def skip(p, check):
    p.keyboard.press('Tab')
    check(p.evaluate('document.activeElement.matches(".skip:focus-visible")'), 'skip-focus')
    if p.evaluate('document.activeElement.matches(".skip")'):
        p.keyboard.press('Enter')
        check(p.evaluate('document.activeElement.id === "inhoud"'), 'skip-target')
    p.evaluate('scrollTo(0,0)')


def menu(p, width, check):
    button = p.locator('header .menu')
    nav = p.locator('#links')
    check(nav.is_visible() == (width > 1040), 'nav-start')
    check(button.is_visible() == (width <= 1040), 'menu-start')
    if width <= 1040 and button.is_visible():
        button.press('Enter')
        check(nav.is_visible() and button.get_attribute('aria-expanded') == 'true', 'menu-enter')
        p.keyboard.press('Tab')
        check(p.evaluate('document.activeElement.matches("#links a:focus-visible")'), 'menu-tab')
        overflow(p, width, check, 'nav')
        p.keyboard.press('Escape')
        check(not nav.is_visible() and button.get_attribute('aria-expanded') == 'false'
              and button.evaluate('e => e === document.activeElement'), 'menu-escape')


def overflow(p, width, check, phase):
    excess = p.evaluate("""() => Math.max(document.body.scrollWidth,
        document.documentElement.scrollWidth) - document.documentElement.clientWidth""")
    check(excess <= 0, f'overflow-{phase}-{excess}px')


def music_links(p, check):
    ids = p.locator('[data-catalogue]').evaluate_all("""cards => cards.map(c => {
        const d = c.id ? c : c.querySelector('[id]');
        return d && d.tabIndex === -1 && c.querySelector('.nummerlink') &&
          c.querySelector('a[href^="https://www.youtube.com/watch?v="]') ? d.id : null
    })""")
    check(len(ids) == len(set(ids)) == 23 and None not in ids, '23-links')
    check(FEATURED in ids, 'featured-target')
    for nr, key in enumerate(ids, 1):
        if not key:
            continue
        reached = p.evaluate("""async id => {
            location.hash = id;
            await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
            const t = document.querySelector(':target');
            if (!t || t.id !== id || !t.getClientRects().length) return false;
            const r = t.getBoundingClientRect();
            return r.bottom > 0 && r.top < innerHeight;
        }""", key)
        check(reached, 'deep-link-' + str(nr))


def music_filters(p, check):
    count = lambda: p.locator('[data-catalogue]:visible').count()
    select, query = p.locator('#soortmuziek'), p.locator('#zoekmuziek')
    check(count() == 23 and query.is_visible(), 'all-music')
    for value, n in [('spotify', 4), ('suriname', 2), ('sranantongo', 1), ('', 23)]:
        select.select_option(value)
        check(count() == n, 'filter-' + (value or 'all'))
    query.fill('Mí Sabi')
    check(count() == 1 and p.locator('#mi-sabi-mi-warti').is_visible(), 'accent-search')
    query.fill('zxq-empty-result')
    check(count() == 0 and p.locator('#lijststatus').is_visible(), 'empty-result')
    p.locator('#wis').click()
    check(count() == 23 and query.input_value() == '', 'filter-reset')
    select.select_option('spotify')
    p.evaluate("location.hash='mi-sabi-mi-warti'")
    p.locator('#mi-sabi-mi-warti').wait_for(state='visible')
    check(count() == 23, 'hidden-deep-link')


def player(p, check, state):
    check(not state['spotify'] and p.locator('#speelvak iframe').count() == 0, 'opt-in')
    links = p.locator('[data-catalogue] a[data-luister]')
    check(links.count() == 4, 'player-tracks')
    for idx, link in enumerate(links.all(), 1):
        href = link.get_attribute('href') or ''
        if not re.fullmatch(r'https://open[.]spotify[.]com/track/[A-Za-z0-9]{22}', href):
            check(False, 'player-url-' + str(idx))
            continue
        link.click()
        mock = p.frame_locator('#speelvak iframe').locator('#synthetic')
        mock.wait_for(state='visible')
        check(p.locator('#speelvak iframe').get_attribute('src') ==
              href.replace('/track/', '/embed/track/'), 'player-frame-' + str(idx))
        check(p.locator('#spotifyapp').get_attribute('href') == href, 'app-link-' + str(idx))
        p.locator('#sluitspeler').click()
        check(not p.locator('#speelvak iframe').count() and
              link.evaluate('el => el === document.activeElement'), 'player-close-' + str(idx))
    check(state['spotify'] == 4, 'mock-player-count')


def districts(p, check):
    check(p.locator('#zo-filter').is_visible(), 'district-filters')
    count = lambda: p.locator('.zo-dossier:visible').count()
    total = count()
    check(total >= 4, 'district-items')
    for key in ('onderwerp', 'soort', 'stand'):
        field = p.locator('#zo-' + key)
        choice = field.select_option(index=1)[0]
        expected = p.locator('.zo-dossier').evaluate_all(
            '(items, [k,v]) => items.filter(i => i.dataset[k] === v).length', [key, choice])
        check(0 < count() == expected < total, 'district-' + key)
        p.locator('#zo-herstel').click()
        check(count() == total and field.input_value() == '', 'district-reset-' + key)
    p.locator('#zo-onderwerp').select_option(label='H-buurt')
    check(not p.locator('#thales').is_visible(), 'district-hide')
    p.evaluate("location.hash='thales'")
    p.locator('#thales').wait_for(state='visible')
    check(count() == total, 'district-deep-link')


def privacy(p, check):
    check(p.locator('#zo-privacy').is_visible(), 'privacy-notice')
    for key in ('waar', 'wat'):
        check('zo-privacy' in (p.locator('#zo-' + key).get_attribute('aria-describedby') or '').split(),
              'privacy-' + key)
    summary = p.locator('#privacy-buurtbericht summary')
    summary.press('Enter')
    check(p.locator('#privacy-buurtbericht p').first.is_visible(), 'privacy-details')
    summary.press('Enter')
    fields = [p.locator('#zo-' + k) for k in ('waar', 'wat', 'idee')]
    # Never invoke a mail app. Only test validation of the blank form and local reset.
    if not fields[1].input_value() and not p.locator('#zo-open').get_attribute('href'):
        p.locator('#zo-open').click()
        check(fields[1].evaluate('n=>n===document.activeElement'), 'empty-message')
    for i, field in enumerate(fields):
        field.fill(f'Synthetic text {i}')
    check(all(f.input_value() for f in fields), 'input')
    p.locator('#zo-wis').click()
    check(not any(f.input_value() for f in fields), 'clear-message')
    check(fields[0].evaluate('n=>n===document.activeElement'), 'clear-focus')
    check(p.evaluate('localStorage.length + sessionStorage.length') == 0, 'no-stored-fields')


def family_status(p, check, state):
    check(p.locator('#familie a[href$="/toegang/"]').is_visible(), 'family-link')
    check(p.locator('#meer-dan-een-familienaam').is_visible(), 'family-explanation')
    check(p.locator('.heritage-sources a').count() == 3, 'family-sources')
    p.locator('.boomstatus summary').press('Enter')
    expect(p.locator('#waaiercode')).to_contain_text(SAMPLE_CODE)
    check(p.locator('#waaierstand').inner_text().startswith('7 vermeldingen'), 'tree-count')
    check(p.locator('#waaierzijden').inner_text() ==
          'Vaderzijde 4 · Moederzijde 4 · Aan beide kanten 1', 'tree-overlap')
    check(p.locator('#waaiercode').inner_text().endswith(SAMPLE_CODE), 'tree-version')
    check(state['history'] == 1, 'single-synthetic-load')
    refresh = p.locator('#waaierververs')
    check(refresh.is_visible(), 'refresh-visible')
    if refresh.is_visible():
        with p.expect_response(lambda r: urlsplit(r.url).path == '/stamboom/historie.js'):
            refresh.click()
        expect(p.locator('#waaiercode')).to_contain_text(SAMPLE_CODE)
        check(state['history'] == 2, 'refresh-count')
        check(p.locator('#waaiercode').inner_text().endswith(SAMPLE_CODE), 'refresh-version')


def family_ui(p, check):
    tree = p.frame_locator('#historische-waaier')
    check(tree.locator('#wheel g[aria-label="Startpunt"]').is_visible(), 'tree-start')
    check(tree.locator('#families button').count() == 4, 'tree-four-lines')
    for side in ('V', 'M'):
        tree.locator(f'button[data-side="{side}"]').press('Enter')
        check(tree.locator('#families button').count() == 2, 'tree-side-' + side)
        tree.locator('#titlex').press('Enter')
        check(tree.locator('#results button').count() == 4, 'tree-names-' + side)
        tree.locator('#sheetx input').fill('Test 7')
        check(tree.locator('#results button').count() == 1, 'tree-filter-' + side)
        p.keyboard.press('Escape')
        check(not tree.locator('#sheetx').is_visible(), 'tree-escape-' + side)
    tree.locator('#homex').press('Enter')
    check(tree.locator('#families button').count() == 4, 'tree-reset')


def accessibility(page, check):
    page.evaluate(Path(os.environ['AXE_PATH']).read_text(encoding='utf-8'))
    violations = page.evaluate('''async () => (await axe.run({runOnly:{type:'tag',
      values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}})).violations.map(v =>
        [v.id,v.nodes.slice(0,4).map(n=>n.target.join('>'))])''')
    for rule, selectors in violations:
        check(False, 'axe-'+rule+'('+','.join(selectors)+')')


def atlas(p, check, state, width):
    expect(p.locator('#atlas-code')).to_contain_text(SAMPLE_CODE)
    check(SAMPLE_CODE in p.locator('#atlas-code').inner_text(),'atlas-version')
    check('7 openbare vermeldingen' in p.locator('#atlas-stand').inner_text(),'atlas-count')
    check('noindex' in p.locator('meta[name=robots]').get_attribute('content'),'atlas-noindex')
    p.locator('[data-tree="lijst"]').click()
    check(p.locator('#list .linkrow').count()==7,'atlas-public-only')
    p.locator('#query').fill('Test 7')
    check(p.locator('#list .linkrow').count()==1,'atlas-search')
    p.locator('[data-tree="waaier"]').click()
    expect(p.locator('#atlas-melding')).to_contain_text('dezelfde')
    check(state['history']==2,'atlas-two-sources')
    overflow(p, width, check, 'atlas-fan')
    p.locator('[data-tree="boom"]').click()
    state['different']=True
    p.locator('[data-tree="waaier"]').click()
    expect(p.locator('#atlas-melding')).to_contain_text('verschillen')
    with p.expect_response(lambda r: urlsplit(r.url).path == '/mifamiribuku/'):
        p.locator('#atlas-ververs').click()
    expect(p.locator('#atlas-code')).to_have_text(re.compile(r'.+[0-9a-f]{12}\.'))
    check(SAMPLE_CODE not in p.locator('#atlas-code').inner_text(),'atlas-updated')
    p.locator('[data-tree="waaier"]').click()
    expect(p.locator('#atlas-melding')).to_contain_text('dezelfde')
    check(state['history']==5,'atlas-refresh')


def public_label(p, check, state, is_atlas):
    # A matched profile is the only source of the personal label.
    state['different']=False
    if is_atlas:
        p.wait_for_load_state('networkidle')
        p.goto(p.url.split('#')[0]+'#start')
        label = p.locator('[data-branch="6"] .kin')
        expect(label).to_have_text('Opa Test')
    else:
        frame = p.frame_locator('#historische-waaier')
        label = frame.locator('#families .c6')
        expect(label).to_have_text('Opa Test')
        label.click()
        expect(frame.locator('#sheetx')).to_contain_text('Test 5')
        p.keyboard.press('Escape')
    # Verify the exact visible state before reloading. The accessibility
    # audit can leave the frame's network-idle marker unset after a reload.
    if is_atlas:
        p.wait_for_load_state('networkidle')
    else:
        expect(frame.locator('#sheetx')).not_to_be_visible()
        expect(frame.locator('#families button')).to_have_count(4)
        expect(p.locator('#waaiercode')).to_contain_text(SAMPLE_CODE)
    state['masked']=True
    p.reload()
    if is_atlas:
        expect(label).to_have_text('Opa van moederskant')
        check('Opa Test' not in p.locator('main').inner_text(), 'atlas-mask')
    else:
        expect(frame.locator('#families button')).to_have_count(3)
        check(label.count()==0, 'fan-mask')
        expect(p.locator('#waaierstand')).to_contain_text('6 vermeldingen')
    if is_atlas:
        p.wait_for_load_state('networkidle')


def run_case(context, base, path, width):
    issues, complete = [], []
    state = {'history': 0, 'spotify': 0}
    p = context.new_page()
    p.set_default_timeout(3500)
    p.set_default_navigation_timeout(7000)

    def check(ok, code):
        if not ok:
            issues.append(code)

    def run(label, action):
        before = len(issues)
        try:
            action()
            if len(issues) == before:
                complete.append(label)
        except Exception as exc:
            # A location and a type are sufficient. Never print page data, URLs or user input.
            typ=next((k for k in ['Execution context','detached','strict mode','Content Security','Timeout','ReferenceError','EvalError','TypeError','intercepts pointer','SyntaxError','Cannot read properties','not visible','Target closed'] if k.lower() in str(exc).lower()),'unknown')
            issues.append(typ+'-loads-'+str(state['history']))
            tb = exc.__traceback__
            while tb.tb_next and tb.tb_next.tb_frame.f_code.co_filename == __file__:
                tb = tb.tb_next
            issues.append(f'{label}@{tb.tb_lineno}/{type(exc).__name__}')

    def route(r):
        url = r.request.url
        if url.startswith(base + '/') and r.request.method == 'GET':
            if urlsplit(url).path == '/stamboom/historie.js':
                state['history'] += 1
                return r.fulfill(status=200, content_type='application/javascript', body=synthetic_history(state))
            return r.continue_()
        if re.fullmatch(r'https://open[.]spotify[.]com/embed/track/[A-Za-z0-9]{22}', url):
            state['spotify'] += 1
            return r.fulfill(status=200, content_type='text/html',
                             body='<!doctype html><p id="synthetic">Synthetic player</p>')
        issues.append('blocked-external-or-write')
        return r.abort()

    try:
        p.route('**/*', route)
        p.on('pageerror', lambda e: issues.append('javascript'))
        p.on('response', lambda r: check(r.status < 400, f'http-{r.status}-{r.request.resource_type}'))
        p.on('requestfailed', lambda r: issues.append('failed-' + r.resource_type))
        run('load', lambda: check(p.goto(base + path).status == 200, 'navigation'))
        if 'load' in complete and path.startswith('/mifamiribuku/'):
            run('atlas-width',lambda: overflow(p,width,check,'atlas-start'))
            run('sync',lambda: atlas(p,check,state,width))
            run('atlas-label',lambda: public_label(p,check,state,True))
            run('end',lambda: overflow(p,width,check,'atlas-end'))
        elif 'load' in complete:
            run('dom', lambda: overview(p, width, check))
            if os.environ.get('AXE_PATH') and width in (320, 1440):
                run('axe', lambda: accessibility(p,check))
            run('width', lambda: overflow(p, width, check, 'start'))
            run('skip', lambda: skip(p, check))
            run('menu', lambda: menu(p, width, check))
            run('extra', lambda: extra(p, path, width, check))
            if path == '/over-mij/':
                check(p.locator('.life summary').count()==5, 'timeline')
                for summary in p.locator('.life summary').all():
                    initial=summary.evaluate('e=>e.parentElement.open')
                    for expected in [not initial,initial]:
                        summary.press('Enter')
                        check(summary.evaluate('e=>e.parentElement.open')==expected,'toggle-details')
            if path == '/fromu/':
                run('23-links', lambda: music_links(p, check))
                run('music-filter', lambda: music_filters(p, check))
                run('mock-player', lambda: player(p, check, state))
            elif path == '/maatschappij/':
                run('district-filter', lambda: districts(p, check))
                run('privacy-clear', lambda: privacy(p, check))
            elif path == '/stamboom/':
                run('mock-status', lambda: family_status(p, check, state))
                run('tree', lambda: family_ui(p, check))
                run('fan-label',lambda: public_label(p,check,state,False))
            elif path == '/toegang/':
                check(p.locator('#inloggen').is_visible() and not p.locator('iframe,input').count(),
                      'public-gate')
            run('end', lambda: overflow(p, width, check, 'end'))
    finally:
        p.close()
    print('FAIL' if issues else 'PASS', width, path, ','.join(complete),
          ','.join(dict.fromkeys(issues)), flush=True)
    return not issues


def main():
    start = time.monotonic()
    count = failed = 0
    handler = functools.partial(Quiet, directory=str(ROOT))
    with ThreadingHTTPServer(('127.0.0.1', 0), handler) as server, sync_playwright() as pw:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = 'http://127.0.0.1:' + str(server.server_port)
        browser = pw.chromium.launch(executable_path=os.environ['CHROMIUM'], headless=True,
            args=['--disable-background-networking', '--disable-component-update',
                  '--dns-prefetch-disable', '--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1'])
        print('Chromium', browser.version, 'local only, synthetic family and Spotify fixtures', flush=True)
        try:
            for width in WIDTHS:
                ctx = browser.new_context(viewport={'width': width, 'height': 900},
                    is_mobile=width < 500, has_touch=width < 500, device_scale_factor=2 if width==390 else 1, service_workers='block',
                    locale='nl-NL', timezone_id='Europe/Amsterdam', reduced_motion='reduce')
                ctx.route('**/*', lambda r: r.abort())  # block any popup or other unhandled request
                ctx.route_web_socket('**/*', lambda ws: ws.close())
                for path in ROUTES:
                    if time.monotonic() - start > 385:
                        print('FAIL time limit, remaining checks not run', flush=True)
                        return 1
                    try:
                        ok = run_case(ctx, base, path, width)
                    except Exception as exc:
                        print('FAIL', width, path, type(exc).__name__, flush=True)
                        ok = False
                    count += 1
                    failed += int(not ok)
                ctx.close()
        finally:
            browser.close()
            server.shutdown()
    print(f'{count} cases, {failed} failed, {time.monotonic()-start:.1f}s', flush=True)
    return int(bool(failed) or count != len(ROUTES)*len(WIDTHS))


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except Exception as exc:
        print('FAIL runner', type(exc).__name__, flush=True)
        raise SystemExit(1)
