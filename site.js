// Google Ads etiketi: telefona / WhatsApp'a dokunma dönüşümleri
const GTAG_ID = 'AW-18649979860';
const DONUSUM = { tel: 'nTcxCJnui9IdENS3gL1F', whatsapp: 'RYo2CJzui9IdENS3gL1F' };
window.dataLayer = window.dataLayer || [];
function gtag(){ dataLayer.push(arguments); }
{
  const s = document.createElement('script');
  s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GTAG_ID;
  document.head.appendChild(s);
  gtag('js', new Date()); gtag('config', GTAG_ID);
}
document.addEventListener('click', e => {
  const a = e.target.closest('a[href^="tel:"], a[href*="wa.me/"]');
  if (a) gtag('event', 'conversion', { send_to: GTAG_ID + '/' + DONUSUM[a.href.startsWith('tel:') ? 'tel' : 'whatsapp'] });
});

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
if (tabs[0]) ac(tabs[0]);

// Kasalar: fotoğraftaki etikete dokununca o metal açılır
const etiket = $$('.tag');
const sec = b => etiket.forEach(x => {
  const on = x === b;
  x.setAttribute('aria-pressed', on);
  document.getElementById(x.dataset.m).hidden = !on;
});
etiket.forEach(b => b.addEventListener('click', () => sec(b)));
if (etiket[0]) sec(etiket[0]);

// Mesaj hazırlama
const form = document.querySelector('.build form');
const mesaj = d => {
  const ne = d.getAll('ne'), bilmiyor = ne.includes('Ne olduğunu bilmiyorum');
  const adlar = ne.filter(x => x !== 'Ne olduğunu bilmiyorum').map(x => x.replace(', ', ' ve ').toLocaleLowerCase('tr'));
  const yer = d.get('nerede'), kadar = d.get('kadar');
  return [
    adlar.length ? `Merhaba, elimde hurda var: ${adlar.join(', ')}.` : 'Merhaba, elimde hurda var.',
    bilmiyor && (adlar.length ? 'Bir kısmının ne olduğunu bilmiyorum.' : 'Ne olduğunu bilmiyorum.'),
    kadar && `Miktarı ${kadar}.`,
    yer && yer !== '-' && `Yeri: ${yer}.`,
    'Fotoğrafını gönderiyorum.',
  ].filter(Boolean).join(' ');
};
const yaz = () => {
  const m = mesaj(new FormData(form));
  document.getElementById('onizle').textContent = m;
  document.getElementById('gonder').href = 'https://wa.me/905451573551?text=' + encodeURIComponent(m);
};
form.addEventListener('change', yaz);
form.addEventListener('submit', e => e.preventDefault());
yaz();

// Haritada listeden seçilen yeri öne çıkar
const harita = document.querySelector('.map-g');
const vurgu = ad => {
  harita.classList.toggle('sec-var', !!ad);
  $$('.y', harita).forEach(g => g.classList.toggle('on', g.dataset.y === ad));
};
$$('.places li').forEach(li => {
  li.addEventListener('pointerenter', () => vurgu(li.dataset.y));
  li.addEventListener('pointerleave', () => vurgu());
});

// Menüde bulunulan bölüm
const io = new IntersectionObserver(es => es.forEach(e => {
  const a = document.querySelector(`.top nav a[href="#${e.target.id}"]`);
  e.isIntersecting ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current');
}), { rootMargin: '-45% 0px -55%' });
$$('.top nav a[href^="#"]').forEach(a => io.observe(document.querySelector(a.hash)));
