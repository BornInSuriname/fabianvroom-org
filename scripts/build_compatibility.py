from pathlib import Path
import base64, hashlib, re, sys
root=Path(sys.argv[1])
# GitHub Project Pages also serves this release under a repository prefix until apex is connected.
for route in ('','over-mij','fromu','mifamiribuku','familiekring','maatschappij','contact'):
 f=root/route/'index.html'; s=f.read_text()
 pre='../' if route else './'
 s=re.sub(r'(href|src)="/(?!/)', lambda m: m[1]+'="'+pre,s)
 if route=='contact':
  # Remove legacy copies before adding one shortcut above the contact options.
  old='<p class="wrap">Zoek je het contact over het familiearchief? <a href="#erfgoed-contact">Naar contact over Mi Famiri Buku</a>.</p>'
  shortcut='<p><a href="#erfgoed-contact">Een familieverhaal of correctie doorgeven</a></p>'
  s=s.replace(old,'').replace(shortcut,'')
  i=s.index('<div class="grid">')
  s=s[:i]+shortcut+s[i:]
 f.write_text(s)
arch='https://mifamiribuku.fabianvroom.org'
def redirect_html(route):
 known=repr(route) if route else 'null'
 js="""(()=>{const prefix='/fabianvroom-org';let path=location.pathname;if(location.hostname==='borninsuriname.github.io'&&path.startsWith(prefix+'/'))path=path.slice(prefix.length);const known=KNOWN;if(known!==null)path=known;else if(!/^\\/persoon\\/[A-Za-z0-9._-]+\\/?$/.test(path))return;const to=new URL('https://mifamiribuku.fabianvroom.org');to.pathname=path.replace(/\\/$/,'');to.search=location.search;to.hash=location.hash;location.replace(to.href)})();""".replace('KNOWN',known)
 digest=base64.b64encode(hashlib.sha256(js.encode()).digest()).decode()
 fallback=arch+(route or '')
 return f"""<!doctype html>
<html lang="nl"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'sha256-{digest}'; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="no-referrer"><title>{'Mi Famiri Buku' if route else 'Pagina niet gevonden'}</title>
<h1>{'Deze pagina staat in Mi Famiri Buku' if route else 'Pagina niet gevonden'}</h1>
<p><a href="{fallback}">Open het openbare familiearchief</a></p>
<script>{js}</script>
</html>
"""
for slug in ('zoeken','stamboom','tijdlijn','onderzoek'):
 p=root/slug;p.mkdir(exist_ok=True);(p/'index.html').write_text(redirect_html('/'+slug))
(root/'404.html').write_text(redirect_html(None))
