const DUR = %DUR%, K = '%K%';
const tl = gsap.timeline({ paused: true });
const q = (s, el = document) => [...el.querySelectorAll(s)];

// fundo: alguns blocos acendem e apagam devagar
q('.viva').forEach(r => { const t = +r.dataset.t; tl.to(r, { opacity: 1, duration: 1.4, yoyo: true, repeat: 1, ease: 'sine.inOut' }, t); });

// cenas: entra limpa, sai com desfoque rápido
q('.cena').forEach((c, i) => {
  const a = +c.dataset.ini, b = +c.dataset.fim;
  tl.set(c, { visibility: 'visible' }, Math.max(0, a - 0.02));
  if (b < DUR) tl.to(c, { autoAlpha: 0, y: -30, filter: 'blur(10px)', duration: 0.22, ease: 'power2.in' }, b - 0.22);
  q('.circ path', c).forEach(p => {
    const L = p.getTotalLength(); gsap.set(p, { strokeDasharray: L, strokeDashoffset: L });
    tl.to(p, { strokeDashoffset: 0, duration: 0.8, ease: 'power2.out' }, a + 0.1);
  });
});

// entradas
q('.e').forEach(e => tl.from(e, { y: 60, autoAlpha: 0, filter: 'blur(12px)', duration: 0.42, ease: 'power3.out' }, +e.dataset.t));
q('.pop[data-t]').forEach(e => tl.from(e, { scale: 0.4, autoAlpha: 0, duration: 0.38, ease: 'back.out(2.2)' }, +e.dataset.t));

// abas: entram no "cada um", acendem no assunto, barrinha enche durante o assunto
q('.aba').forEach((ab, i) => {
  const a = +ab.dataset.ini, b = +ab.dataset.fim, bar = ab.querySelector('i');
  tl.fromTo(ab, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.3, ease: 'power2.out', immediateRender: false }, %TABS% + i * 0.08);
  tl.to(ab, { backgroundColor: 'rgba(163,230,53,.18)', borderColor: K, color: '#ffffff', duration: 0.25 }, a);
  tl.fromTo(bar, { scaleX: 0 }, { scaleX: 1, duration: b - a, ease: 'none', immediateRender: false }, a);
  tl.to(ab, { backgroundColor: '#161616', borderColor: '#262626', color: '#F4F4F0', duration: 0.25 }, b);
});

// celular: tela torta some, tela certa aparece
q('.tela.torta').forEach(e => tl.to(e, { autoAlpha: 0, scale: 0.9, duration: 0.3 }, +e.dataset.fim));
q('[data-mostra]').forEach(e => tl.fromTo(e, { opacity: 0, scale: 1.08 }, { opacity: 1, scale: 1, duration: 0.4, ease: 'power3.out', immediateRender: false }, +e.dataset.mostra));
q('[data-esconde]').forEach(e => tl.to(e, { autoAlpha: 0, scale: 0.6, duration: 0.2 }, +e.dataset.esconde));
// contorno que se desenha em volta do texto pequeno; some antes do zoom
q('.traco').forEach(r => {
  const L = r.getTotalLength(), t = +r.dataset.t;
  gsap.set(r, { strokeDasharray: L, strokeDashoffset: L });
  tl.to(r, { strokeDashoffset: 0, duration: 0.45, ease: 'power2.inOut' }, t);
});
// zoom dentro da tela do celular (a tela corta o que passa)
q('[data-zoom]').forEach(z => {
  const t = +z.dataset.zoom;
  tl.to(q('.ol', z), { opacity: 0, duration: 0.15 }, t - 0.1);
  tl.to(z, { scale: 2.7, duration: 0.7, ease: 'power3.inOut' }, t);
});
// carregamento que não termina
q('[data-carrega]').forEach(e => {
  const t = +e.dataset.carrega, f = +e.dataset.ate, d = f - t;
  tl.to(e, { scaleX: 0.55, duration: d * 0.3, ease: 'power1.out' }, t);
  tl.to(e, { scaleX: 0.68, duration: d * 0.7, ease: 'none' }, t + d * 0.3);
});
q('[data-gira]').forEach(e => tl.to(e, { rotation: 1080, duration: DUR, ease: 'none' }, +e.dataset.gira));
q('[data-conta]').forEach(e => {
  const [de, ate] = e.dataset.conta.split(',').map(Number), p = { v: de };
  tl.to(p, { v: ate, duration: +e.dataset.d, ease: 'none', onUpdate: () => { e.textContent = Math.round(p.v); } }, +e.dataset.t);
});
// cursor volta e clica no próximo da lista
q('[data-cursor]').forEach(c => {
  const t = +c.dataset.cursor, k = +c.dataset.clique;
  tl.fromTo(c, { x: 820, y: 40, autoAlpha: 0 }, { x: 700, y: 80, autoAlpha: 1, duration: 0.4, immediateRender: false }, t);
  tl.to(c, { x: 560, y: 128, duration: Math.max(0.3, k - t - 0.4), ease: 'power2.inOut' }, t + 0.4);
  tl.to(c, { scale: 0.8, duration: 0.08, yoyo: true, repeat: 1 }, k);
});
q('[data-acende]').forEach(e => tl.to(e, { backgroundColor: 'rgba(163,230,53,.16)', borderColor: K, duration: 0.2 }, +e.dataset.acende));
// riscos e checks
q('[data-risca]').forEach(e => tl.to(e, { scaleX: 1, duration: 0.3, ease: 'power2.out' }, +e.dataset.risca));
q('[data-marca]').forEach(e => {
  const t = +e.dataset.marca;
  tl.to(e, { backgroundColor: K, borderColor: K, duration: 0.18 }, t);
  tl.fromTo(e.querySelector('svg'), { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.3, ease: 'back.out(3)', immediateRender: false }, t);
});
// placa balança
q('.placa').forEach(p => tl.fromTo(p, { rotation: -9 }, { rotation: 0, duration: 1.4, ease: 'elastic.out(1,0.35)', immediateRender: false }, +p.dataset.t));

// legenda
q('.lg').forEach(l => {
  const a = +l.dataset.ini, b = +l.dataset.fim;
  tl.set(l, { visibility: 'visible' }, a);
  tl.from(l, { scale: 0.92, autoAlpha: 0, duration: 0.14, ease: 'power2.out' }, a);
  tl.set(l, { visibility: 'hidden' }, b);
});

tl.to({}, { duration: 0.01 }, DUR - 0.01);
window.__timelines = window.__timelines || {};
window.__timelines['main'] = tl;
