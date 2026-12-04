// 주소의 해시와 이전·다음 버튼을 토론 단계에 연결합니다.
const links = [...document.querySelectorAll('nav a')];
const sections = links.map(link => document.getElementById(link.hash.slice(1)));
const previous = document.getElementById('previous');
const next = document.getElementById('next');
const position = document.getElementById('position');
let active = 0;

function show(focusHeading = false) {
  active = Math.max(0, links.findIndex(link => link.hash === location.hash));
  sections.forEach((section, index) => {
    section.hidden = index !== active;
    if (index === active) links[index].setAttribute('aria-current', 'step');
    else links[index].removeAttribute('aria-current');
  });
  previous.disabled = active === 0;
  next.disabled = active === sections.length - 1;
  position.textContent = `${active + 1} / ${sections.length}`;
  if (focusHeading) sections[active].querySelector('h2').focus({preventScroll: true});
}

function go(index) {
  if (index >= 0 && index < sections.length) location.hash = links[index].hash;
}

previous.addEventListener('click', () => go(active - 1));
next.addEventListener('click', () => go(active + 1));
window.addEventListener('hashchange', () => show(true));
document.addEventListener('keydown', event => {
  if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
  if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
  event.preventDefault();
  go(active + (event.key === 'ArrowLeft' ? -1 : 1));
});
document.querySelector('.controls').hidden = false;
show();
