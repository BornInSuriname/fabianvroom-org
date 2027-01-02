/* Geen opslag, upload of publicatie. Het voorstel blijft in deze tab tot de download. */
(() => {
  'use strict';
  const by = id => document.getElementById(id);
  const panel = by('werkblad');
  if (!panel) return;
  const route = by('kies-pagina'), track = by('kies-nummer'), status = by('redactiestatus');
  const pages = Array.from(panel.querySelectorAll('[data-pagina]'));
  const allFields = page => Array.from(page.querySelectorAll('[data-veld]'));
  const active = () => pages.find(page => page.dataset.pagina === route.value);
  const field = name => active().querySelector('[data-veld="' + name + '"]');
  const initialTrack = Array.from(track.options).find(option => option.defaultSelected)?.value;
  const valid = el => el.value.trim() && !/[<>\x00-\x1f]|@@/.test(el.value) && el.value.length <= el.maxLength;
  const dirty = () => track.value !== initialTrack || pages.some(p => allFields(p).some(el => el.value !== el.defaultValue));
  let saved = false;
  function preview() {
    by('proeftitel').textContent = field('titel').value;
    by('proeftekst').textContent = field('omschrijving').value;
    by('herstel').disabled = !allFields(active()).some(el => el.value !== el.defaultValue) &&
      (route.value !== 'home' || track.value === initialTrack);
    by('bewaar').disabled = !dirty();
  }
  function show() {
    pages.forEach(page => page.hidden = page !== active());
    preview();
  }
  function announce() {
    saved = false;
    status.textContent = dirty() ? 'Je voorstel is nog niet gedownload.' : '';
    preview();
  }
  route.addEventListener('change', show);
  track.addEventListener('change', () => {route.value='home'; show(); announce();});
  for (const page of pages) {
    for (const el of allFields(page)) el.addEventListener('input', () => {
      el.removeAttribute('aria-invalid');
      announce();
    });
  }
  by('herstel').addEventListener('click', () => {
    for (const el of allFields(active())) { el.value = el.defaultValue; el.removeAttribute('aria-invalid'); }
    if (route.value === 'home') track.value = initialTrack;
    announce();
    field('titel').focus();
    status.textContent = 'De oorspronkelijke tekst van deze pagina is hersteld.';
  });
  by('bewaar').addEventListener('click', () => {
    const data = {versie:6, startnummer:track.value, paginas:{}};
    const titles = new Set();
    for (const page of pages) {
      const row = {};
      for (const el of allFields(page)) {
        const key = el.dataset.veld;
        const value = el.value.trim();
        const duplicate = key === 'titel' && titles.has(value.toLowerCase());
        if (!valid(el) || duplicate) {
          route.value = page.dataset.pagina;
          show();
          el.setAttribute('aria-invalid','true');
          status.textContent = duplicate ? 'Geef elke pagina een eigen titel.' :
            'Gebruik gewone tekst op één regel, zonder HTML of dubbele apenstaartjes. Laat geen velden leeg.';
          el.focus();
          return;
        }
        row[key] = value;
      }
      titles.add(row.titel.toLowerCase());
      data.paginas[page.dataset.pagina] = row;
    }
    const a = document.createElement('a');
    const blob = new Blob([JSON.stringify(data,null,2)+'\n'], {type:'application/json'});
    const url = URL.createObjectURL(blob);
    a.download = 'redactie.json';
    a.href = url;
    a.click();
    setTimeout(() => URL.revokeObjectURL(url), 30000);
    saved = true;
    status.textContent = 'Download gestart. Controleer het bestand in je downloads. Er is niets gepubliceerd.';
  });
  window.addEventListener('beforeunload', e => {
    if (!saved && dirty()) {e.preventDefault();e.returnValue = true;}
  });
  if (active() && initialTrack) {show();panel.hidden = false;}
})();