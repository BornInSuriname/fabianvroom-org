(() => {
  const page = document.querySelector('#fromu');
  if (!page) return;
  const one = selector => page.querySelector(selector);
  const items = [...page.querySelectorAll('[data-catalogue]')];
  const search = one('#zoekmuziek'), select = one('#soortmuziek');
  const normal = text => text.normalize('NFD').replace(/[\u0300-\u036f]/g, '')
    .replace(/[’']/g, '').toLowerCase().trim();
  const catalog = items.map(card => {
    const tags = normal(card.dataset.catalogue);
    const aliases = (tags.includes('hiphop') ? ' rap hip-hop' : '') +
      (tags.includes('gospel') ? ' worship' : '');
    const title = card.querySelector('h3').textContent;
    const subtitle = card.querySelector('.op-youtube div span')?.textContent || '';
    return {card, tags, text: normal([title, subtitle, tags, aliases].join(' '))};
  });
  function filter() {
    const words = normal(search.value).split(/\s+/);
    let count = 0;
    for (const {card, tags, text} of catalog) {
      card.hidden = !(words.every(word => text.includes(word)) && tags.includes(select.value));
      if (!card.hidden) count++;
    }
    one('#lijststatus').textContent = count
      ? count + (count === 1 ? ' nummer' : ' nummers')
      : 'Geen nummers gevonden. Kies een ander filter of wis je zoekopdracht.';
    for (const group of page.querySelectorAll('[data-muziekgroep]')) {
      group.hidden = !group.querySelector('[data-catalogue]:not([hidden])');
    }
    one('#wis').disabled = !(search.value || select.value);
  }
  function clearSearch() {
    search.value = '';
    select.value = '';
    filter();
  }
  one('#muziekzoek').hidden = false;
  search.addEventListener('input', filter);
  select.addEventListener('change', filter);
  one('#wis').addEventListener('click', () => {clearSearch(); search.focus();});
  filter();

  // A direct link still opens its song when a previous filter hid that song.
  function reveal(hash) {
    if (!hash) return;
    const target = document.getElementById(hash.slice(1));
    if (target?.closest('[data-catalogue]')?.hidden) {
      clearSearch();
      target.focus({preventScroll: true});
      target.scrollIntoView({block: 'start'});
    }
  }
  window.addEventListener('hashchange', () => reveal(location.hash));
  for (const link of page.querySelectorAll('a[href^="#"]')) {
    link.addEventListener('click', event => {
      if (!(event.ctrlKey || event.shiftKey || event.altKey || event.metaKey || event.button)) {
        reveal(link.hash);
      }
    });
  }
  reveal(location.hash);

  // The unenhanced anchors remain usable without JavaScript or clipboard access.
  const canonical = document.querySelector('link[rel="canonical"]')?.href;
  if (canonical && navigator.clipboard?.writeText) {
    for (const link of page.querySelectorAll('.nummerlink')) {
      const title = link.closest('[data-catalogue]').querySelector('h3').textContent;
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'nummerlink';
      button.textContent = 'Kopieer link';
      button.setAttribute('aria-label', 'Kopieer link naar ' + title);
      let timer;
      button.addEventListener('click', async () => {
        const url = canonical + link.hash;
        const status = one('#deelstatus');
        clearTimeout(timer);
        try {
          await navigator.clipboard.writeText(url);
          status.textContent = 'Link naar ' + title + ' gekopieerd.';
          button.textContent = 'Gekopieerd';
          timer = setTimeout(() => {button.textContent = 'Kopieer link';}, 2500);
        } catch {
          status.textContent = 'Kopiëren is geblokkeerd. Kopieer de geselecteerde link zelf.';
          const input = document.createElement('input');
          input.readOnly = true;
          input.value = url;
          input.setAttribute('aria-label', 'Kopieer deze link naar ' + title);
          input.className = 'kopieveld';
          button.replaceWith(input);
          input.focus();
          input.select();
          input.addEventListener('blur', () => input.replaceWith(button), {once: true});
        }
      });
      link.replaceWith(button);
    }
  }
  const slot = one('#speler'), mount = one('#speelvak');
  let caller;
  const close = () => {
    mount.replaceChildren();
    slot.hidden = true;
    (caller && caller.offsetParent ? caller : search).focus();
  };
  one('#sluitspeler').addEventListener('click', close);
  slot.addEventListener('keydown', event => {if (event.key === 'Escape') close();});
  for (const link of page.querySelectorAll('[data-luister]')) {
    if (location.protocol === 'file:') continue;
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.shiftKey || event.altKey || event.metaKey || event.button) return;
      const track = /^https:\/\/open\.spotify\.com\/track\/([A-Za-z0-9]{22})$/.exec(link.href);
      if (!track || page.clientWidth < 280) return;
      event.preventDefault();
      caller = link;
      const title = link.dataset.luister;
      one('#speeltitel').textContent = title;
      one('#spotifyapp').href = link.href;
      one('#spotifyapp').textContent = 'Open ' + title + ' in Spotify';
      const iframe = document.createElement('iframe');
      iframe.title = 'Spotify-speler voor ' + title;
      iframe.allow = 'autoplay; encrypted-media; fullscreen; picture-in-picture';
      iframe.referrerPolicy = 'no-referrer';
      iframe.src = 'https://open.spotify.com/embed/track/' + track[1];
      iframe.height = '152';
      mount.replaceChildren(iframe);
      slot.hidden = false;
      slot.focus({preventScroll:true});
      slot.scrollIntoView({block:'center'});
    });
  }
})();
