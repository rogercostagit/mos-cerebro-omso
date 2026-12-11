---
tipo: modelo
status: aguardando-aprovacao
estilo: 1
formato: carrossel
tamanho: 1080x1350
baseado_em: "estilo 1 · Blocos do roger-os (Modelos/estilos.md), copiado em 2026-12-11 a pedido do Roger"
motor: outro:svg+chrome (gerador em Python) e HyperFrames para os vídeos
---

# Estilo 1 · Blocos (na marca da omeusite.online)

> Pedido do Roger em 2026-12-11: trazer o estilo 1 de carrossel da marca pessoal dele (roger-os) para a omeusite.online. Só o estilo veio, nenhum conteúdo. Quando ele pedir **“carrossel no estilo 1”**, siga este arquivo sem perguntar como é.

## O que muda da marca pessoal para a omeusite.online
- **Cabeçalho e autor:** símbolo da marca (globo branco no preto, `Memoria/visual/avatar-instagram.png`) + “omeusite.online” + “Sites por assinatura”. Nada de foto ou nome do Roger.
- **Cor de destaque:** `#A5B4FC` (o glow da marca). O roxo `#3730A3` some no fundo preto; ele entra em botões e preenchimentos, não em texto.
- **Fundo escuro:** este estilo é a exceção à regra “carrossel com fundo branco” da [[identidade-visual]]. Vale só quando o post for no estilo 1.

## Regras do estilo
- **Fundo:** #101010 com o campo de blocos de 120 px por cima a 25% de opacidade.
- **Título:** Albert Sans 300 branca (fonte da marca); o destaque em **Fraunces itálico 300** na cor de destaque. Sem caixa alta, sem travessão.
- **Texto de apoio:** Albert Sans 400 cinza (#A3A3A3); a frase forte em 500 branca.
- **Caixas (cards):** vidro: fundo desfocado por trás, #161616 a 60%, borda #262626, cantos de 28 px, grade de quadradinhos (16 px, #1F1F1F a #313131, alguns faltando) no canto direito sumindo para a esquerda.
- **Ícones:** 3D em vidro. Se houver PNG do ícone (`imagens/icone-<nome>.png`, recortado, fundo transparente), usa ele; sem ele, o gerador desenha o vidro em SVG a partir do ícone Lucide. ~64 px dentro das caixas, ~98 px no topo do slide de item.
- **Capa:** imagem de ponta a ponta com a cena um pouco abaixo do topo; os blocos do fundo sobem por cima na parte de baixo (falhados só nas pontas). Sem imagem, a capa leva uma ilustração desenhada (navegador, celular) no lugar.
- **Slide 2 com imagem:** imagem de ponta a ponta embaixo do texto, sumindo em degradê de baixo para cima.
- **Cabeçalho:** símbolo + nome + linha de apoio no alto à esquerda, paginação “02/06” à direita. Autor no rodapé só na capa.
- **Fecho:** texto + seta + pincelada na cor de destaque (sem botão).
- **Animação:** capa e slide 2 estáticos (PNG). Do slide 3 em diante, vídeo de 6 s: as caixas sobem uma por vez, o que tem dentro entra em seguida (linhas, checks, botões, cursor) e os quadradinhos piscam. Título, texto, cabeçalho e ícones ficam parados. No fecho, só a pincelada se desenha. Último quadro igual ao PNG.

## Arquivos
- `gerador/base.py`: todas as peças (fundo, título, cards de vidro, ícones, cabeçalho, pincelada, cursor) e a saída `render()` (PNG) e `mp4()` (vídeo).
- `gerador/fundo_pixels.py`: o campo de blocos.
- `fontes/Fraunces-Italic.ttf` (Albert Sans vem de `Memoria/visual/fonts/`), `vendor/gsap.min.js`.
- `referencia/`: o ícone de vidro e os quadradinhos de referência.
- Ícones Lucide: `~/mos-recursos/icones/lucide/`.

## Como fazer um carrossel novo
1. Pasta `Carrosseis/AAAA-MM-DD-slug/` com `design/gerador/gerar.py`:
   ```python
   import os, sys
   AQUI = os.path.dirname(os.path.abspath(__file__)); PASTA = os.path.normpath(os.path.join(AQUI, '..', '..'))
   sys.path.insert(0, os.path.join(PASTA, '..', '..', 'Modelos', 'estilo-1', 'gerador'))
   import base; from base import *
   base.SLUG, base.TOTAL, base.IMG = 'slug', 6, os.path.join(PASTA, 'imagens')
   S = {'01': ..., '02': ...}
   render(S, PASTA)                     # PNGs + previa.png
   if '--mp4' in sys.argv: mp4(S, ANIM, PASTA)
   ```
2. Exemplo completo: [[2026-12-11-site-sem-complicacao]] (`Carrosseis/2026-12-11-site-sem-complicacao/design/gerador/gerar.py`).
3. `py -3 gerar.py` para os PNGs; `py -3 gerar.py --mp4` para os vídeos.

## Correções
- (a empresa acrescenta aqui)
