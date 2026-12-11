const DUR = %DUR%;
const tl = gsap.timeline({ paused: true });
const q = (s, el = document) => [...el.querySelectorAll(s)];
const cenas = q('.cena');

// pranchas: a nova desliza da direita e empurra a anterior para a esquerda
cenas.forEach((c, i) => {
  const a = +c.dataset.ini, b = +c.dataset.fim;
  gsap.set(c, { zIndex: i + 1 });
  tl.set(c, { visibility: 'visible' }, Math.max(0, a - 0.02));
  if (i > 0) tl.fromTo(c, { x: 1080 }, { x: 0, duration: 0.55, ease: 'power3.inOut', immediateRender: false }, a - 0.04);
  if (b < DUR) { tl.to(c, { x: -1080, duration: 0.55, ease: 'power3.inOut' }, b - 0.04); tl.set(c, { visibility: 'hidden' }, b + 0.55); }
  // empurrão lento no miolo, para nada ficar parado
  tl.fromTo(q('.miolo', c), { scale: 1 }, { scale: 1.035, duration: b - a + 0.5, ease: 'none', transformOrigin: '50% 45%' }, a);
  // barra de progresso do Reels inteiro: continua de onde parou, sem recomeçar na troca
  const L = 940, fimc = Math.min(DUR, b + 0.55), barra = q('.hd .lin i', c);
  gsap.set(barra, { width: L * a / DUR });
  tl.fromTo(barra, { width: L * a / DUR }, { width: L * fimc / DUR, duration: fimc - a, ease: 'none', immediateRender: false }, a);
});

// status do cabeçalho: um valor por vez
q('.st span').forEach(s => {
  const t = +s.dataset.t, f = +s.dataset.f;
  gsap.set(s, { autoAlpha: 0 });
  tl.fromTo(s, { autoAlpha: 0, y: 10 }, { autoAlpha: 1, y: 0, duration: 0.25, immediateRender: false }, t);
  if (f < DUR) tl.to(s, { autoAlpha: 0, y: -10, duration: 0.18 }, f - 0.18);
});

// frase: bloco aparece, palavras entram (desfoque -> nítido) quando são ditas
q('.tb').forEach(b => {
  const a = +b.dataset.ini, f = +b.dataset.fim;
  tl.set(b, { visibility: 'visible' }, Math.max(0, a - 0.06));
  if (f < DUR) tl.to(b, { autoAlpha: 0, duration: 0.12 }, f - 0.12);
  q('.w', b).forEach(w => tl.from(w, { autoAlpha: 0, y: 12, filter: 'blur(10px)', duration: 0.26, ease: 'power2.out' }, Math.max(0, +w.dataset.t - 0.05)));
});

// objetos
q('.o').forEach(o => {
  const t = +o.dataset.t, fx = o.dataset.fx, r = +o.dataset.rot || 0;
  gsap.set(o, { rotation: r, transformOrigin: '50% 50%' });
  if (fx === 'sobe') tl.from(o, { y: 160, autoAlpha: 0, filter: 'blur(14px)', duration: 0.5, ease: 'power3.out' }, t);
  else if (fx === 'pop') tl.from(o, { scale: 0.6, autoAlpha: 0, duration: 0.4, ease: 'back.out(2)' }, t);
  else if (fx === 'nada') tl.from(o, { autoAlpha: 0, duration: 0.01 }, t);
  else if (fx === 'aparece') tl.from(o, { autoAlpha: 0, duration: 0.3 }, t);
  else if (fx === 'carimbo') {
    tl.from(o, { scale: 2.3, autoAlpha: 0, duration: 0.2, ease: 'power4.in' }, t);
    tl.to(o, { x: '+=6', duration: 0.04, yoyo: true, repeat: 3, ease: 'none' }, t + 0.2);
  } else if (fx === 'cursor') {
    const dx = +o.dataset.dx, dy = +o.dataset.dy;
    tl.fromTo(o, { x: dx + 240, y: dy + 320, autoAlpha: 0 }, { x: dx, y: dy, autoAlpha: 1, duration: 0.7, ease: 'power2.out', immediateRender: false }, t);
    tl.to(o, { scale: 0.82, transformOrigin: '20% 15%', duration: 0.1, yoyo: true, repeat: 1 }, +o.dataset.clique);
    tl.to(o, { autoAlpha: 0, duration: 0.25 }, +o.dataset.clique + 0.8);
  }
  if (o.dataset.apaga) tl.to(o, { autoAlpha: 0.38, scale: 0.96, filter: 'grayscale(1)', duration: 0.35, ease: 'power2.out' }, +o.dataset.apaga);
});

// peças com tempo próprio dentro dos objetos
q('[data-entra]').forEach(e => tl.from(e, { autoAlpha: 0, y: 40, filter: 'blur(8px)', duration: 0.35, ease: 'power3.out' }, +e.dataset.entra));
q('[data-pop]').forEach(e => tl.from(e, { scale: 0, autoAlpha: 0, duration: 0.35, ease: 'back.out(2.4)' }, +e.dataset.pop));
q('[data-cresce]').forEach(e => tl.from(e, { scaleY: 0, transformOrigin: '50% 100%', duration: +e.dataset.d || 0.35, ease: 'power2.out' }, +e.dataset.cresce));
q('[data-estica]').forEach(e => tl.from(e, { scaleX: 0, duration: +e.dataset.d || 0.6, ease: 'power2.inOut' }, +e.dataset.estica));
q('[data-mostra]').forEach(e => tl.to(e, { opacity: 1, duration: 0.3 }, +e.dataset.mostra));
q('[data-esconde]').forEach(e => tl.to(e, { opacity: 0, duration: 0.25 }, +e.dataset.esconde));
q('[data-verde]').forEach(e => tl.to(e, { backgroundColor: '#16A34A', duration: 0.2 }, +e.dataset.verde));
q('[data-acende]').forEach(e => tl.to(e, { backgroundColor: '#1295FB', color: '#ffffff', duration: 0.2 }, +e.dataset.acende));
q('[data-surge]').forEach(e => tl.from(e, { opacity: 0, duration: 0.25 }, +e.dataset.surge));
q('.traco[data-t]').forEach(p => {
  const L = p.getTotalLength(), t = +p.dataset.t;
  gsap.set(p, { strokeDasharray: L, strokeDashoffset: L });
  tl.to(p, { strokeDashoffset: 0, duration: +p.dataset.d || 0.3, ease: 'power2.inOut' }, t);
});
// vagas da cena 1: robô ou foto entra por cima do número
q('[data-vira]').forEach(e => tl.fromTo(e, { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.3, ease: 'back.out(2)', immediateRender: false }, +e.dataset.vira));

q('[data-encolhe]').forEach(e => tl.to(e, { scaleX: 0.35, duration: 0.6, ease: 'power2.inOut' }, +e.dataset.encolhe));
// contadores
q('[data-conta]').forEach(e => {
  const [de, ate] = e.dataset.conta.split(',').map(Number), t = +e.dataset.t, d = +e.dataset.d, p = { v: de };
  const upd = () => { e.textContent = Math.round(p.v).toLocaleString('pt-BR'); };
  upd();
  tl.to(p, { v: ate, duration: d, ease: 'power1.inOut', onUpdate: upd }, t);
});
// digitação
q('[data-digita]').forEach(s => {
  const full = s.dataset.digita, t = +s.dataset.t, p = { n: 0 };
  const upd = () => { s.textContent = full.slice(0, Math.round(p.n)); };
  upd();
  tl.to(p, { n: full.length, duration: +s.dataset.d || 0.6, ease: 'none', onUpdate: upd }, t);
});
// cursor de texto piscando
q('.car').forEach(c => tl.to(c, { opacity: 0, duration: 0.02, yoyo: true, repeat: 15, repeatDelay: 0.26 }, +c.dataset.t || 0));
// moldura roxa pulsando ("inclusive esse aqui")
q('.moldura').forEach(m => {
  const t = +m.dataset.t;
  tl.to(m, { opacity: 1, duration: 0.2 }, t);
  tl.to(m, { opacity: 0.35, duration: 0.35, yoyo: true, repeat: 3, ease: 'sine.inOut' }, t + 0.2);
  tl.to(m, { opacity: 0, duration: 0.25 }, +m.dataset.f);
});
// brilho do contador
q('.contador').forEach(c => tl.fromTo(c, { boxShadow: '0 0 0px rgba(18,149,251,0)' }, { boxShadow: '0 0 90px rgba(18,149,251,.75)', duration: 0.5, yoyo: true, repeat: 1, immediateRender: false }, +c.dataset.brilho));

tl.to({}, { duration: 0.01 }, DUR - 0.01);
window.__timelines = window.__timelines || {};
window.__timelines['main'] = tl;
