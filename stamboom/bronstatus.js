/* Voor beide openbare weergaven. Gebruik de al gevalideerde openbare lijst.
   Geen tweede gegevensaanvraag, geen opslag en geen toegang tot de familieversie. */
(() => {
  'use strict';
  async function lijstcode(rows) {
    if (!window.crypto?.subtle) return;
    const visible = rows.map(r => JSON.stringify([r.n, r.b || '', r.d || ''])).sort();
    const bytes = new TextEncoder().encode(JSON.stringify(visible));
    const hash = new Uint8Array(await window.crypto.subtle.digest('SHA-256', bytes));
    return Array.from(hash.slice(0, 6), n => n.toString(16).padStart(2, '0')).join('');
  }

  // De openbare atlas en de ingesloten waaier kunnen op verschillende momenten laden.
  // Geef alleen de lijstcode door, nooit de gegevens zelf.
  const frame = window.frameElement;
  if (frame?.id === 'atlas-waaier') {
    if (typeof geschiedenis !== 'undefined') geschiedenis.then(async rows => {
      if (!Array.isArray(rows)) return;
      const code = await lijstcode(rows.filter(r => r.status));
      if (code && frame.contentDocument === document) {
        frame.dataset.lijstcode = code;
        frame.dispatchEvent(new Event('lijstklaar'));
      }
    }).catch(() => {});
    return;
  }
  if (!frame && document.querySelector?.('script[data-atlascode]')) {
    if (typeof geschiedenis !== 'undefined') {
      window.openbareLijstcode = geschiedenis.then(rows => Array.isArray(rows)
        ? lijstcode(rows.filter(r => r.status)) : null).catch(() => null);
    }
    return;
  }
  if (!frame || frame.id !== 'historische-waaier') return;
  const host = frame.ownerDocument;
  const line = host.getElementById('waaierstand');
  const sides = host.getElementById('waaierzijden');
  const version = host.getElementById('waaiercode');
  const refresh = host.getElementById('waaierververs');
  if (!line || !sides || !version || !refresh) return;

  // De knop hoort bij het bovenliggende document. Laat een nieuwe lading
  // de oude callback vervangen, ook na een herhaling vanuit de waaier.
  let pending = true;
  let loaded = 0;
  let active = false;
  const current = () => frame.contentWindow === window && frame.contentDocument === document;
  function loading() {
    pending = true;
    line.textContent = 'De openbare namenlijst wordt opgehaald…';
    sides.textContent = '';
    version.textContent = '';
    refresh.setAttribute('aria-disabled', 'true');
  }
  function renew() {
    if (pending || !current()) return;
    loading();
    window.location.reload();
  }
  loading();
  refresh.hidden = false;
  refresh.onclick = renew;

  function failed() {
    if (!current()) return;
    pending = false;
    loaded = 0;
    line.textContent = 'De openbare namenlijst kon niet worden geladen.';
    refresh.removeAttribute('aria-disabled');
  }

  // De code identificeert de zichtbare lijst, niet de achterliggende GEDCOM.
  // Geen afgeschermde plaatsen, persoonsgegevens uit andere velden of interne ID’s.
  async function signature(rows) {
    const code = await lijstcode(rows);
    if (!code || pending || !current()) return;
    version.textContent = 'Versie van de getoonde namen en datums · ' + code;
  }

  function show(all) {
    if (!current()) return;
    if (!Array.isArray(all) || !document.querySelector('#wheel g[aria-label="Startpunt"]')) return failed();
    const rows = all.filter(p => p.status);
    let father = 0, mother = 0, overlap = 0;
    for (const p of rows) {
      // Dezelfde telling als bij Namen. Eén profiel kan meerdere posities hebben.
      const left = p.a.some(n => n.toString(2)[1] === '0');
      const right = p.a.some(n => n.toString(2)[1] === '1');
      if (left) father++;
      if (right) mother++;
      if (left && right) overlap++;
    }
    const now = new Date();
    const date = new Intl.DateTimeFormat('nl-NL', {
      day: 'numeric', month: 'long', year: 'numeric', hour: '2-digit',
      minute: '2-digit', timeZone: 'Europe/Amsterdam'
    }).format(now);
    const count = rows.length === 1 ? '1 vermelding' : rows.length + ' vermeldingen';
    line.textContent = count + ' · Opgehaald op ' + date + ' (Nederlandse tijd)';
    sides.textContent = 'Vaderzijde ' + father + ' · Moederzijde ' + mother + ' · Aan beide kanten ' + overlap;
    loaded = now.getTime();
    pending = false;
    refresh.removeAttribute('aria-disabled');
    signature(rows).catch(() => { /* Bij een onbeschikbare controlecode blijft de ophaaltijd staan. */ });
  }

  if (typeof geschiedenis === 'undefined') return failed();
  geschiedenis.then(show).catch(failed);
  // Een actieve verkenning mag bij terugkeer uit een ander tabblad niet verdwijnen.
  for (const type of ['pointerdown', 'keydown', 'input']) {
    document.addEventListener(type, () => { active = true; }, {once: true, capture: true});
  }
  function resume() {
    if (pending || document.hidden || !current()) return;
    if (loaded && Date.now() - loaded < 15 * 60 * 1000) return;
    if (!active && host.activeElement !== frame) renew();
  }
  document.addEventListener('visibilitychange', resume);
  window.addEventListener('pageshow', event => { if (event.persisted) resume(); });
})();
