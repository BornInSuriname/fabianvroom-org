(() => {
  const page = document.querySelector('#fromu');
  if (!page) return;
  const one = selector => page.querySelector(selector);
  const items = [...page.querySelectorAll('[data-catalogue]')];
  const search = one('#zoekmuziek'), select = one('#soortmuziek');
  const normal = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim();
  function filter() {
    const words = normal(search.value).split(/\s+/);
    let count = 0;
    for (const card of items) {
      const match = normal(card.querySelector('h3').textContent + ' ' + card.dataset.catalogue);
      card.hidden = !(words.every(word => match.includes(word)) && match.includes(select.value));
      if (!card.hidden) count++;
    }
    one('#lijststatus').textContent = count ? count + (count === 1 ? ' resultaat' : ' resultaten') : 'Geen resultaten. Kies een ander filter of wis je zoekopdracht.';
    for (const group of page.querySelectorAll('[data-muziekgroep]')) {
      group.hidden = !group.querySelector('[data-catalogue]:not([hidden])');
    }
    one('#wis').disabled = !(search.value || select.value);
  }
  one('#muziekzoek').hidden = false;
  search.addEventListener('input', filter);
  select.addEventListener('change', filter);
  one('#wis').addEventListener('click', () => {search.value = ''; select.value = ''; filter(); search.focus();});
  filter();
  const slot = one('#speler'), mount = one('#speelvak');
  let caller;
  const close = () => {
    mount.replaceChildren();
    slot.hidden = true;
    (caller && caller.offsetParent ? caller : search).focus();
  };
  one('#sluitspeler').addEventListener('click', close);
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
