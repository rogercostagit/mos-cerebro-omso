---
tipo: processo
setor: marketing
dono:
automacao: parcial
modulo: marketing/editor-video
formato_padrao: ambos          # youtube | reels | ambos
gravacao: camera               # camera | tela-e-webcam (padrão: câmera cheia; às vezes tela e webcam, avisar no pedido)
canal_youtube: (ainda não existe)
estilo_padrao: auto            # auto (a IA escolhe pelo material e pelo assunto) | padrao-01 … padrao-10 (Reels)
legenda: perguntar             # perguntar | sempre | nunca (legenda que acompanha a fala)
---

# Editar vídeo

## Objetivo
Da gravação bruta ao MP4 pronto, com edição de alto ritmo, sem timeline manual.

## Gatilho
A pessoa manda o caminho de um vídeo, de um áudio ou dos dois.

## Passo a passo
1. **[Pessoa]** Gravar (câmera e tela separadas, repetir a frase quando errar).
2. **[IA]** Criar o projeto e transcrever palavra a palavra. Com `legenda: perguntar`, pergunte se este vídeo leva legenda (nos Reels, sugira sim; sugira também pelo que a empresa escolheu nos últimos vídeos). Com `sempre` ou `nunca`, siga sem perguntar. Quando a mesma resposta se repetir 3 vezes, proponha fixar aqui.
3. **[IA]** Listar cortes: erros, falsos começos, repetições (fica a última tentativa), trechos prolixos.
4. **[IA]** Plano de motions: o quê, em qual palavra, quanto tempo, estilo. No Reels, o estilo é um dos padrões de `modelos/estilos/video/`: com `estilo_padrao: auto`, a IA escolhe pelo “Precisa de” e pelo “Bom para”, com vantagem para os preferidos da empresa, e diz qual foi. Na identidade da empresa. Ícones e logos em SVG, animados, em caixas iguais (grupo quando a fala cita vários itens); o estilo da empresa nos Aprendizados abaixo vence o padrão do editor.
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
- 2026-12-20 · Roger (Reels site por assinatura) · Cabeçalho do estilo sistema: o status fica na mesma altura do capítulo (os dois acima da barra de progresso), com "status" pequeno logo em cima; nunca em cima da linha.
- 2026-12-20 · Roger · Transição de pixels mais lenta e suave (~0,6 s para cobrir e ~0,6 s para revelar, com fade).
- 2026-12-20 · Roger · Objetos sempre centralizados na tela; ícone ou balão de apoio entra na frente do objeto principal, não ao lado.
- 2026-12-20 · Roger · Texto com fundo (balão, pílula, carimbo) tem largura do conteúdo (fit-content), nunca largura fixa.
- 2026-12-20 · Roger · Carimbos retos (sem rotação) e centralizados embaixo da caixa a que se referem.
- 2026-12-20 · Roger · Rótulos e linhas de cards começam com maiúscula (Criação, Ajustes, Entrega, Mensalidade, Taxa…); valores concretos no lugar de "R$ ·····".
- 2026-12-20 · Roger · Cena que fecha um raciocínio (último check, preço) fica mais tempo na tela: inserir pausa na voz (~1,3 s) antes da próxima cena.
- 2026-12-20 · Roger · Cards deixam espaço embaixo (não grudar no rodapé): subir o bloco inteiro quando o último elemento passa de ~y 1600.
- 2026-12-20 · Roger · Logo da marca em cena com ícones de vidro vai no mesmo vidro, para não destoar.
- 2026-12-20 · Roger (capa do Reels) · Ícones em grupo ficam juntos e centralizados (gap ~44 px), não espalhados de ponta a ponta; frase de fecho da capa sem caixa, em branco, só a palavra de destaque na cor da marca.
- 2026-12-23 · Roger (Reels Google Maps, aprovado na v1) · Variação clara do estilo sistema: fundo branco em todas as cenas, texto preto, tudo em Albert Sans, roxo #3730A3 só em pontos estratégicos, ícones 3D em vidro fosco (Gemini). Foto real só quando o assunto pedir (fachada, loja).
- 2026-12-24 · Roger (título de capa) · Título grande chamativo, já com número e promessa ("3 dicas para sua empresa aparecer no Google Maps"); regra completa em [[tom-de-voz]], "Títulos de capa".
