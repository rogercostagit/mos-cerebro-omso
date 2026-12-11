---
tipo: modelo
status: aguardando-aprovacao
formato: reels
tamanho: 1080x1920
exemplo: "[[reels-site-gratis]]"
---

> **omeusite.online (2026-12-11):** estilo copiado do roger-os a pedido do Roger; só o estilo, sem conteúdo. Aqui não há rosto nem voz do Roger como marca pessoal: a voz é da empresa (ver [[tom-de-voz]]) e o perfil é @omeusite.online. Fundo azul-marinho trocado pelo **roxo escuro da marca #211D60** (grade igual); destaque em Fraunces itálico **#A5B4FC**; selo do pé: “omeusite.online · sites por assinatura”. O `build.py` e o `capa.py` em `projeto/` são o código de referência do Reels de exemplo de lá: mantenha a mecânica (anima.js, estilo.css, audio.py, mixar.py) e troque **todas** as cenas, textos e imagens. Os sons ficam em `Midia/sons-reels/` (fora do git). O que este arquivo diz abaixo sobre o Roger vale como regra do estilo, não da marca.

# Modelo de Reels: planta técnica (só voz, tudo em traço)

> Criado para o [[reels-site-gratis]] (parte 2 do Mailflare), aprovado pelo Roger em 2026-12-08. Quando ele pedir “estilo planta” ou “igual ao do site grátis”, siga este arquivo.

## Quando usar
Reels só com a voz do Roger, sem rosto, que explica como algo é montado (site, sistema, passo a passo). Use para variar do [[reels-sistema]].

## A tela
- **Fundo:** azul-marinho #0A1F3D com grade de planta (linhas a cada 30 px e mais fortes a cada 120 px) e vinheta.
- **Troca de prancha:** a nova desliza da direita e empurra a anterior para a esquerda.
- **Marca-d’água:** o número da prancha em Fraunces itálico, bem apagado.
- **Selo técnico no pé:** prancha `0n / 07`, rev., data e “roger costa · sites & ia”.

## Cabeçalho
- À esquerda: `prancha 0n · nome`.
- À direita: a **cota** (status em mono azul) que muda com a fala.
- Embaixo: a régua com pontas. A barra azul é o progresso do Reels inteiro.

## Texto
- A frase se monta no tempo da fala, em Albert Sans 300 branco, e serve de legenda.
- O destaque vai em Fraunces itálico azul #1295FB.
- Dados em IBM Plex Mono.

## Objetos
- Tudo em **traço branco que se desenha** no tempo da palavra dita, com os helpers do `build.py`:
  - `R`, `L`, `C`, `P` e `TX`;
  - `navegador()` e `wireframe()`;
  - `cota()`: linha de cota com setas e a medida no meio;
  - `check()`: check azul.
- Risco, destaque e “cor” do site em azul grosso.
- Logos reais (SVG) em caixa de traço branco, cada um na palavra dita.

## Arquivos de partida
O projeto fica em `projeto/` (código, fontes e GSAP). Os sons ficam em `Midia/sons-reels/`.

Para um Reels novo:
1. Copie `projeto/` para `~/mos-videos/<slug>/` e os sons para `sons/`.
2. Ponha o áudio em `fonte/bruto.m4a`.
3. Rode `transcrever.py`, `muletas.py` (com os cortes no `audio.py`) e `audio.py`.
4. Troque as pranchas do `build.py`.
5. Para o render: `npx hyperframes render -q delivery -f 30 -o renders/v1-mudo.mp4`, depois `python mixar.py renders/v1-mudo.mp4 renders/v1.mp4`. A capa sai com `python capa.py`.
