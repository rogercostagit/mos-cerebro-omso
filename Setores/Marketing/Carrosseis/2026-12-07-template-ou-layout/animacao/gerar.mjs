// Gera um projeto HyperFrames por slide animado (s02..s05) a partir das camadas em assets/.
// Uso: node gerar.mjs  → depois, em cada sNN/: npx hyperframes render -q delivery -f 30 -o ../../slides/template-ou-layout-NN.mp4
import { mkdirSync, copyFileSync, writeFileSync } from "node:fs";

// camadas que entram (em ordem) e o instante de entrada de cada uma
const SLIDES = {
  s02: { dur: 5.5, camadas: [["a", 0.3], ["b", 1.3], ["c", 1.9], ["d", 2.5]] },
  s03: { dur: 5.5, camadas: [["a", 0.3], ["b", 1.3], ["c", 1.9], ["d", 2.5]] },
  s04: { dur: 5, camadas: [["a", 0.3], ["b", 0.9], ["c", 1.5], ["d", 2.1]] },
  s05: { dur: 5, camadas: [["a", 0.4], ["b", 1.2]] },
};

for (const [s, { dur, camadas }] of Object.entries(SLIDES)) {
  mkdirSync(`${s}/media`, { recursive: true });
  for (const n of ["fundo", ...camadas.map(([c]) => c)]) copyFileSync(`assets/${s}-${n}.png`, `${s}/media/${n}.png`);
  writeFileSync(`${s}/package.json`, JSON.stringify({ name: `template-ou-layout-${s}`, private: true, type: "module" }));
  writeFileSync(`${s}/hyperframes.json`, '{ "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json" }');

  const imgs = camadas.map(([c], i) =>
    `  <img id="${c}" class="clip camada" src="media/${c}.png" data-start="0" data-duration="${dur}" data-track-index="${i + 1}" />`).join("\n");
  // o browser (camada "a" dos slides 2 e 3) sobe mais devagar; balões e cards sobem com um leve "pulo"
  const js = camadas.map(([c, t]) => {
    const grande = c === "a" && (s === "s02" || s === "s03");
    return `tl.fromTo("#${c}", {opacity:0, y:${grande ? 60 : 90}}, {opacity:1, y:0, duration:${grande ? 0.9 : 0.7}, ease:"${grande ? "power3.out" : "back.out(1.6)"}"}, ${t});`;
  }).join("\n");

  writeFileSync(`${s}/index.html`, `<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1350" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
html,body{margin:0;background:#fff}
#root{position:relative;width:1080px;height:1350px;overflow:hidden}
#root img{position:absolute;left:0;top:0;width:1080px;height:1350px}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="${dur}" data-width="1080" data-height="1350">
  <img id="fundo" class="clip" src="media/fundo.png" data-start="0" data-duration="${dur}" data-track-index="0" />
${imgs}
</div>
<script>
const tl = gsap.timeline({ paused: true });
tl.set({}, {}, ${dur});
${js}
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
`);
  console.log(`${s}: ${camadas.length} camada(s), ${dur}s`);
}
