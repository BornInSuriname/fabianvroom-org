const toggle = document.querySelector('.menu');
const nav = document.getElementById('links');
const compact = matchMedia('(max-width: 1120px)');
function setMenu(open) {
  toggle.hidden = !compact.matches;
  toggle.setAttribute('aria-expanded', String(open));
  nav.hidden = compact.matches && !open;
}
toggle.addEventListener('click', () => setMenu(nav.hidden));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && compact.matches && !nav.hidden) {
    setMenu(false);
    toggle.focus();
  }
});
compact.addEventListener('change', () => setMenu(false));
setMenu(false);

document.addEventListener('click', event => {
  if (compact.matches && !nav.hidden && !nav.contains(event.target) && !toggle.contains(event.target)) {
    setMenu(false);
  }
});
