const toggle = document.querySelector('.menu');
const nav = document.getElementById('links');
const compact = matchMedia('(max-width: 1040px)');
function setMenu(open) {
  toggle.hidden = !compact.matches;
  nav.hidden = compact.matches && !open;
  toggle.setAttribute('aria-expanded', String(open));
  nav.classList.toggle('open', open);
}
toggle.addEventListener('click', () => setMenu(nav.hidden));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && compact.matches && !nav.hidden) {
    setMenu(false);
    toggle.focus();
  }
});
document.addEventListener('click', event => {
  if (!toggle.contains(event.target) && compact.matches && !nav.hidden) setMenu(false);
});
document.addEventListener('focusin', event => {
  if (!nav.contains(event.target) && !toggle.contains(event.target) && compact.matches && !nav.hidden) setMenu(false);
});
compact.addEventListener('change', () => setMenu(false));
setMenu(false);
