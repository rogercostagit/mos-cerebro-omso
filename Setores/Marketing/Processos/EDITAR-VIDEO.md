---
tipo: processo
setor: marketing
dono:
automacao: parcial
modulo: marketing/editor-video
formato_padrao: ambos          # youtube | reels | ambos
gravacao: camera               # camera | tela-e-webcam (padrão: câmera cheia; às vezes tela e webcam, avisar no pedido)
canal_youtube: (ainda não existe)
legenda: perguntar             # perguntar | sempre | nunca (legenda que acompanha a fala)
---

# Editar vídeo

## Objetivo
Da gravação bruta ao MP4 pronto, com edição de alto ritmo, sem timeline manual.

## Gatilho
A pessoa grava e manda o caminho do arquivo.

## Passo a passo
1. **[Pessoa]** Gravar (câmera e tela separadas, repetir a frase quando errar).
2. **[IA]** Criar o projeto e transcrever palavra a palavra. Com `legenda: perguntar`, pergunte se este vídeo leva legenda (nos Reels, sugira sim; sugira também pelo que a empresa escolheu nos últimos vídeos). Com `sempre` ou `nunca`, siga sem perguntar. Quando a mesma resposta se repetir 3 vezes, proponha fixar aqui.
3. **[IA]** Listar cortes: erros, falsos começos, repetições (fica a última tentativa), trechos prolixos.
4. **[IA]** Plano de motions: o quê, em qual palavra, quanto tempo, estilo. Na identidade da empresa. Ícones e logos em SVG, animados, em caixas iguais (grupo quando a fala cita vários itens); o estilo da empresa nos Aprendizados abaixo vence o padrão do editor.
5. **[Pessoa · aprova o plano]** Cortes + motions (mais ou menos motion).
6. **[IA]** Escrever a edição, conferir (lint 0 erro, snapshot), renderizar.
7. **[Pessoa · aprova o vídeo]** Ou pede ajustes (cada ajuste vira aprendizado).
8. **[IA]** Título, descrição e capítulos no tom de voz; thumbnail (processo `CRIAR-THUMBNAIL.md`).
9. **[IA]** Registrar em `Setores/Marketing/Videos/` com o caminho do render.

## Aprovações
Passos 5 e 7.

## Onde pode dar errado
- Corte que come palavra.
- Texto na tela repetindo a fala.
- Render enchendo o disco (renders antigos: apagar só com ok).

## Aprendizados
