const $$ = (q, r = document) => [...r.querySelectorAll(q)];

// Sekmeler
const tabs = $$('[role=tab]');
const ac = (t, odak) => {
  tabs.forEach(x => {
    const on = x === t;
    x.setAttribute('aria-selected', on);
    x.tabIndex = on ? 0 : -1;
    document.getElementById(x.getAttribute('aria-controls')).hidden = !on;
  });
  if (odak) t.focus();
};
tabs.forEach((t, i) => {
  t.addEventListener('click', () => ac(t));
  t.addEventListener('keydown', e => {
    const n = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }[e.key];
    if (n === undefined) return;
    e.preventDefault();
    ac(tabs[(n + tabs.length) % tabs.length], true);
  });
});
ac(tabs[0]);

// Kasalar: fotoğraftaki etikete dokununca o metal açılır
const etiket = $$('.tag');
const sec = b => etiket.forEach(x => {
  const on = x === b;
  x.setAttribute('aria-pressed', on);
  document.getElementById(x.dataset.m).hidden = !on;
});
etiket.forEach(b => b.addEventListener('click', () => sec(b)));
sec(etiket[0]);
