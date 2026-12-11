---
tipo: modelo
status: aguardando-aprovacao
formato: reels
tamanho: 1080x1920
baseado_em: "[[2026-12-04-danielolli-assinaturas-gratis-github]]"
exemplo: "[[reels-meu-time-de-marketing]]"
---

> **omeusite.online (2026-12-11):** estilo copiado do roger-os a pedido do Roger; só o estilo, sem conteúdo. Aqui não há rosto nem voz do Roger como marca pessoal: a voz é da empresa (ver [[tom-de-voz]]) e o perfil é @omeusite.online. Destaque da frase em Fraunces itálico **#A5B4FC** no escuro e **#3730A3** no papel; a barra de progresso do cabeçalho também em #A5B4FC. Onde o modelo usa a foto do Roger, use o símbolo da marca (`Memoria/visual/avatar-instagram.png`) ou tire o elemento. O `build.py` e o `capa.py` em `projeto/` são o código de referência do Reels de exemplo de lá: mantenha a mecânica (anima.js, estilo.css, audio.py, mixar.py) e troque **todas** as cenas, textos e imagens. Os sons ficam em `Midia/sons-reels/` (fora do git). O que este arquivo diz abaixo sobre o Roger vale como regra do estilo, não da marca.

# Modelo de Reels: sistema (motion em tela cheia, sem rosto)

> O Roger pediu em 2026-12-04 para salvar este estilo: “esse estilo ficou muito bom”. É o estilo do Reels [[reels-meu-time-de-marketing]] (“Meu time de marketing tem 8 integrantes”). Quando ele pedir um “Reels no estilo sistema” ou “igual ao do meu time de marketing”, siga este arquivo sem perguntar como é.

## Quando usar
Reels só com a voz do Roger (gravação de áudio, sem rosto), todo em motion. Funciona bem para lista, bastidor e “antes e depois”: cada frase vira uma tela que se monta enquanto ele fala.

## A tela (1080×1920, 30 fps)
- **Fundo que alterna a cada troca de capítulo:**
  - escuro: #0E0E0E, com grade fina quase invisível e vinheta;
  - papel cinza claro com textura (`midia/texturas/papel-claro.jpg`).
- **Troca de capítulo:** um painel novo sobe de baixo por cima do anterior, com cantos arredondados. Dentro do painel, um zoom lento faz a tela nunca ficar parada.
- **Marca-d’água:** um número enorme em Fraunces itálico, bem apagado, no canto de baixo (`01` a `07`).

## Cabeçalho (fixo no alto)
- **À esquerda, o capítulo em mono** (IBM Plex Mono), em minúsculas: `// o time`, `// antes`, `// troca 1`, `// troca 2`, `// a soma`, `// a regra`, `// a lista`.
- **À direita, um status** que muda junto com a história: `8 integrantes`, `1 pessoa`, `#01 / 07`, `7 ia + 1 eu`, `aprovado`.
- **Barra de progresso embaixo do cabeçalho:** uma linha cinza de ponta a ponta, com uma barra roxa por cima.
  - A barra roxa é o **progresso do Reels inteiro**, não da cena.
  - Ela começa vazia no primeiro quadro, cresce sem parar e de forma contínua enquanto o vídeo passa, e chega ao fim exatamente quando o Reels acaba.
  - Na troca de painel ela não recomeça: continua do ponto em que estava.
  - Como fazer: em cada cena, a barra vai de `ini / DUR` a `fim / DUR` da largura, com `ease: 'none'`. Assim as cenas emendam sem salto.
  - No v3 do [[reels-meu-time-de-marketing]], a barra ainda enchia um pedaço fixo a cada troca. A partir dos próximos Reels, vale a regra acima.

## Texto
- **Frase grande no alto, que se monta palavra por palavra no tempo da fala.** Cada palavra entra saindo do desfoque. A frase é a própria legenda: não tem faixa de legenda separada.
- **Tipografia:**
  - todo o texto em **Albert Sans 300**;
  - o destaque de cada frase (uma ou duas palavras) em **Fraunces itálico 300**, na cor: roxo #9C8BFF no escuro e #5B45E0 no papel;
  - dados, contagens e status em **IBM Plex Mono**.
- **Escrita:** minúsculas nos status e carimbos (nada de CAIXA ALTA), sem travessão.

## Animação que se repete (o “sistema”)
1. A tarefa antiga (“eu”) fica cinza e encolhe um pouco.
2. O card da ferramenta sobe de baixo, saindo do desfoque, com o logo em SVG, o nome e uma linha do que faz.
3. Entra um **carimbo** torto, roxo, que bate e treme.

Além disso, sempre que a fala cita algo concreto, entra um objeto que mostra a ideia:
- gráfico de barras com uma barra estourando a média;
- pílulas que surgem;
- lista de arquivos que se escreve;
- linha de versões `v1 → v2 → v3`;
- mini calendário com check;
- contador mono de `0` a `7`;
- cursor clicando em “Aprovar”;
- moldura roxa pulsando na borda da tela (“inclusive este vídeo”).

**Ritmo:** troca de cena a cada 2 a 5 s e algo novo entrando a cada 1 ou 2 s.

## Personagens e logos
- **Grupo de figuras repetidas:** cada uma com uma cor (os 7 robôs em pixels: verde-água, roxo, amarelo, rosa, azul, verde-limão e vermelho). O logo de ferramenta mantém a cor original.
- **Logos sempre em SVG**, dentro de caixas do mesmo tamanho.
- **Foto do Roger:** o retrato atual.

## Fecho
- Lista final com os itens se marcando um por um. Depois vem o CTA em texto.
- Enquanto a automação do Direct estiver travada pela Meta, o CTA é “Gostou? Curte e comenta.” mais uma pergunta, com o coração enchendo e a caixa de comentário. Quando a automação voltar, pode ser “comenta PALAVRA”.

## Som
- Voz com passa-alta de 70 Hz, a −14 LUFS.
- Trilha bem baixa, a −30 LUFS.
- Efeitos secos: papel na troca de painel, batida no carimbo, tique no contador e clique no botão. Nada agudo.

## Capa
Fundo escuro de pixels com o título em Albert Sans 300 e o destaque em Fraunces. Embaixo do título vai a grade de figuras ou logos e um carimbo, tudo dentro do meio 3:4 da tela, que é a parte que aparece na grade do perfil.

## Arquivos de partida
O projeto fica em `projeto/` nesta pasta (código, fontes e GSAP). Os efeitos e a trilha ficam em `Midia/sons-reels/` (fora do git por serem .wav).
Para um Reels novo: copie `projeto/` para `~/mos-videos/<slug>/`, copie `Midia/sons-reels/` para `sons/` dentro dele, ponha o áudio em `fonte/bruto.m4a` e troque as cenas do `build.py`. Depois de aprovado, o vídeo final e a capa vão para `Videos/` no cérebro e a pasta de `~/mos-videos/` é apagada (regra do Roger, 2026-12-06).

## Correções
- 2026-12-06 (Roger, Reels do Muse): quando a frase do alto tem 4 linhas, os cards começam mais embaixo (y 760 em vez de 600) para não grudar no texto. O `anima.js` do projeto agora faz a barra de progresso do Reels inteiro, e o `audio.py` grava `fonte/dur-voz.txt`.
- 2026-12-04 (Roger): salvar este estilo. A barra roxa do cabeçalho é a barra de progresso do Reels inteiro: fica fixa, vai enchendo conforme o vídeo passa e chega ao fim quando ele acaba.
