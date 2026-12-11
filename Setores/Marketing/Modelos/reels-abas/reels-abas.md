---
tipo: modelo
status: aguardando-aprovacao
formato: reels
tamanho: 1080x1920
baseado_em: "[[2026-12-06-pedrorick-ffmpeg-9]]"
exemplo: "[[reels-site-espanta-cliente]]"
---

> **omeusite.online (2026-12-11):** estilo copiado do roger-os a pedido do Roger; só o estilo, sem conteúdo. Aqui não há rosto nem voz do Roger como marca pessoal: a voz é da empresa (ver [[tom-de-voz]]) e o perfil é @omeusite.online. Cor do post padrão: **#A5B4FC** (glow da marca); o roxo #3730A3 pode entrar no preenchimento da aba da vez. O `build.py` e o `capa.py` em `projeto/` são o código de referência do Reels de exemplo de lá: mantenha a mecânica (anima.js, estilo.css, audio.py, mixar.py) e troque **todas** as cenas, textos e imagens. Os sons ficam em `Midia/sons-reels/` (fora do git). O que este arquivo diz abaixo sobre o Roger vale como regra do estilo, não da marca.

# Modelo de Reels: abas (lista com placar no alto, sem rosto)

> O Roger pediu em 2026-12-06 para salvar este estilo, a partir do Reels do FFmpeg 9 do @pedrorick.ia: “gostei do estilo, os botões de cada assunto lá em cima, a barrinha passando quando termina de falar”. Nas nossas cores: preto e fundo em pixels. Quando ele pedir “Reels no estilo abas”, siga este arquivo.

## Quando usar
Reels só com a voz do Roger, todo em motion, com **um número fechado de assuntos** (3 a 6): novidades de uma ferramenta, “5 coisas que…”, passo a passo. Cada assunto mostra prova na tela (comando, print, número).

## A tela (1080×1920, 30 fps)
- **Fundo:** o campo de blocos pixelados do estilo 1 (blocos de 120 px em tons de #000000 a #161616, linha fina), trocando de tom devagar. Por cima, um brilho bem suave da cor do post no centro e vinheta.
- **Linhas de circuito:** traços finos (branco a 8%) entrando pelas laterais, com cotovelo de 45° e um ponto na ponta. Mudam de lugar a cada assunto.
- **Zona segura:** nada importante nos 220 px de cima nem nos 380 px de baixo, fora a legenda.

## As abas (o que define o estilo)
- **Uma fileira de abas no alto** (y ≈ 200), uma por assunto, mesma largura, cantos de 14 px: número mono pequeno (`01`) + nome curto em Albert Sans 500 (`WebP`, `AV1`, `Atenção`).
- **Entram no fim do gancho**, quando a fala anuncia a lista, uma depois da outra (0,08 s de intervalo, subindo de 12 px).
- **Aba da vez:** fundo na cor do post a 35%, borda na cor, texto branco. **Já faladas:** fundo #161616, texto branco. **Por vir:** fundo #0E0E0E, texto cinza #6B6B6B.
- **Barrinha embaixo de cada aba** (3 px, cor do post): enche de 0 a 100% do primeiro ao último segundo do assunto, `ease: 'none'`, e fica cheia depois. Assunto por vir: sem barra.
- Na troca de assunto, a aba nova acende (0,25 s) no mesmo quadro em que o título novo entra.

## Cada assunto
1. **Rótulo mono** espaçado, na cor a 70%: `02 / codificação`, `03 / desde a versão 8.1`.
2. **Título** em Albert Sans 300 branco, com a palavra-chave em 500 na cor, com brilho suave (sombra da cor a 40%, 30 px). Entra saindo do desfoque.
3. **Janelas tipo app** que sobem por baixo: #121212, borda #262626, cantos de 24 px, barra de título com três bolinhas, nome à esquerda e etiqueta mono à direita (`hardware`, `demonstração ilustrativa`). Dentro, o que prova a fala:
   - terminal com o comando se digitando (IBM Plex Mono, cursor piscando) e a saída aparecendo;
   - barras de antes e depois com o número em cima (`½ do tempo`, `−40% no tamanho`);
   - lista de arquivos se marcando com check e contador (`6 scripts corrigidos`);
   - card com logo em SVG e pílula de status (`pronto`, `✓ v9`).
4. **Uma janela nova a cada 3 a 5 s**, algo mexendo a cada 1 a 2 s.

## Gancho e fecho
- **Gancho (antes das abas):** rótulo mono pequeno (`edição de vídeo com ia`), título enorme com o nome da coisa e um selo na cor (o “9” numa caixa), linha de pílulas `Claude Code → FFmpeg → vídeo` e uma janela de terminal com a prova (`ffmpeg -version`).
- **Aba de alerta:** se tiver um “cuidado”, ela é a penúltima ou a última, com ícone de alerta e a palavra grande na cor, em tela própria.
- **Fecho:** as abas todas cheias, depois “comenta” e a palavra numa pílula grande na cor. Enquanto a automação do Direct estiver travada pela Meta, siga o CTA do [[reels-sistema]].

## Legenda
- Pílula escura (#0E0E0E a 85%, borda #262626, cantos de 16 px) no terço de baixo (y ≈ 1500).
- 2 a 4 palavras por vez, no tempo da fala, Albert Sans 500 branca; a palavra-chave na cor do post.

## Tipografia e escrita
- Albert Sans (300 nos títulos, 500 no destaque, nas abas e na legenda), IBM Plex Mono para terminal, rótulos e etiquetas. Sem serifa, sem itálico.
- Minúsculas nos rótulos e etiquetas, sem travessão.

## Som
Igual ao [[reels-sistema]]: voz com passa-alta de 70 Hz a −14 LUFS, trilha a −30 LUFS, tique seco quando a aba acende e quando cada linha do terminal aparece.

## Como montar
HyperFrames (HTML + GSAP) como o [[reels-sistema]]. As abas são um componente fixo por cima de todas as cenas; a largura de cada barrinha é calculada pelo início e fim do assunto na transcrição.

## Correções
- 2026-12-06 (Roger): salvar este estilo, nas nossas cores (preto, fundo pixelado).
- 2026-12-06 (Roger): aprovou o primeiro Reels no estilo ([[reels-site-espanta-cliente]], v2). O estilo vale a partir daqui.

## Arquivos de partida
O projeto fica em `projeto/` nesta pasta (código, fontes e GSAP). Os efeitos e a trilha ficam em `Midia/sons-reels/` (fora do git por serem .wav).
Para um Reels novo: copie `projeto/` para `~/mos-videos/<slug>/`, copie `Midia/sons-reels/` para `sons/` dentro dele, ponha o áudio em `fonte/` e troque as cenas do `build.py`. Depois de aprovado, o vídeo final e a capa vão para `Videos/` no cérebro e a pasta de `~/mos-videos/` é apagada (regra do Roger, 2026-12-06).
