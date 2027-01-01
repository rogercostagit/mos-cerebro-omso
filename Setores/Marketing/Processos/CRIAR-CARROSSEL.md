---
tipo: processo
setor: marketing
dono:
automacao: parcial
modulo: marketing/criador-carrossel
motor_padrao: figcraft         # figcraft | html (no próprio computador) | paper | figma | imagem | outro:<nome>
estilo_padrao: auto            # auto (a IA escolhe pelo assunto) | padrao-01 … padrao-12 | nome de um estilo da empresa
visual_padrao: identidade      # identidade (estrutura da referência + visual da empresa) | clonar
animacao: perguntar            # slides em vídeo (MP4): perguntar | nunca | sempre
motor_animacao: hyperframes    # quem anima os slides em vídeo (vem com o Editor de Vídeo)
imagens: perguntar             # imagem que não está no banco de mídia: perguntar | gerar | pexels
---

# Criar carrossel

## Objetivo
Carrossel pronto para publicar, no tom e na cara da empresa, a partir de algo que já provou funcionar.

## Gatilho
Referência com `formato_sugerido: carrossel` e `status: aprovado`, link enviado pela pessoa, ou só um assunto (sem referência: a estrutura vem de um dos padrões do framework).

## Passo a passo
1. **[IA]** Pegar a referência (imagens em `_brutos/` ou baixar pelo link).
2. **[IA]** Transcrever slide a slide: texto, hierarquia, posições, fotos, decorativos.
3. **[IA]** Design system: com `visual_padrao: identidade`, usar cores e fontes de `Memoria/identidade-visual.md` e manter só a estrutura/anatomia; com `clonar`, extrair da referência. **Sem referência**, a estrutura vem do `estilo_padrao`: com `auto`, a IA escolhe entre `modelos/estilos/carrossel/` (framework) e `Setores/Marketing/Modelos/` (da empresa) pelo “Bom para” de cada um, com vantagem para os preferidos da empresa (`Memoria/identidade-visual.md`), sem repetir o do último carrossel, e diz qual escolheu, sem perguntar. **Identidade vazia**: os slides saem com o visual padrão; avisar uma vez que dá para definir em **painel → Marca**.
4. **[IA]** Escrever o texto novo no tom de voz (tabela slide | original | novo), legenda e CTA. Se o CTA for “comenta X”, sugerir a palavra-chave.
5. **[Pessoa · aprova o texto]** Antes de montar.
6. **[IA]** Formato: com `animacao: perguntar`, uma pergunta só, com opções: **estático**, **alguns slides em vídeo** (quais e o que se mexe em cada um) ou **todos em vídeo**. Sugira a resposta pelo histórico (campo `formato` dos últimos carrosséis) e pelos slides que já eram vídeo na referência. Com `nunca` ou `sempre`, siga sem perguntar. Grave `formato` e `slides_video` no arquivo do carrossel.
7. **[IA]** Imagens: para cada slide que pede imagem (foto, objeto, ilustração, fundo), primeiro procurar no banco de mídia (`cerebro/Midia/`). Não tem: com `imagens: perguntar`, uma pergunta só para todos os slides, sugerindo por slide **banco de fotos** (Pexels, grátis, foto real genérica), **gerar com IA** (específica da empresa) ou **gerar com o rosto** da pessoa. A imagem sai **sem texto**, no formato do espaço do slide, e entra no banco aguardando aprovação; depois vai para `imagens/` na pasta do carrossel. Sem o Banco de Mídia instalado: reaproveitar, usar as da empresa ou gerar com a skill image-gen.
8. **[IA]** Montar no motor, **olhar cada slide pronto** (texto cortado, sobra, contraste) e exportar PNG 1080×1350 de **todos** os slides, inclusive os que vão virar vídeo (o PNG é a capa e o último quadro do vídeo).
9. **[IA]** Slides em vídeo: animar no `motor_animacao` a partir do slide montado e renderizar MP4 1080×1350 com o mesmo nome do PNG, em `slides/`. O projeto da animação fica em `animacao/`, na pasta do carrossel.
10. **[Pessoa · aprova os slides]** `status: aprovado` (ou `corrigir`).
11. **[IA]** Se tiver palavra-chave: criar/atualizar `Setores/Marketing/Iscas/<palavra>.md` para o Direct/Isca.
12. **[IA]** Se a escolha de formato se repetiu nos últimos 3 carrosséis e o cabeçalho ainda diz `perguntar`, proponha fixar o padrão (`nunca` ou `sempre`) aqui no cabeçalho. Só mude com o ok.

## Aprovações
Passos 5 e 10.

## Onde pode dar errado
- Texto que copia a referência em vez de adaptar.
- Dado inventado para preencher slide.
- Imagem grande travando o Paper (reduzir para ~1080 px).
- Vídeo salvo fora da pasta do carrossel (ex.: `~/mos-videos/`): a publicação e o painel não acham. MP4 sempre em `slides/`.
- Vídeo cujo último quadro não bate com o PNG: quem vê a capa estranha a troca.

## Aprendizados
- 2026-12-24 · Roger (Tipográfico) · No Padrão 10, destaque em peso 800, não 500; fundos alternados entre roxo e branco.
- 2026-12-24 · Roger (motor) · O motor padrão continua o FigCraft; o `html` só quando ele pedir.
- 2026-12-24 · Roger (visual) · Alternar fundo branco e roxo da marca entre os slides; slides animados (linha que se desenha, objeto que se mexe); capa com título grande, mas sem tomar o slide (~96 px em 4 linhas); objeto precisa ser entendido de cara (verificação = selo com check).
- 2026-12-24 · Roger (título de capa) · Título grande chamativo, já com número e promessa ("3 dicas para sua empresa aparecer no Google Maps"); regra completa em [[tom-de-voz]], "Títulos de capa".
- 2026-12-29 · Roger · O anúncio de R$ 97 para grupos do Facebook é um carrossel completo com vários slides.
- 2026-12-29 · Roger · Nas listas de benefícios, iniciar cada item com maiúscula e não colocar vírgula no fim. Manter a identidade dos modelos anteriores, em especial o branco com vidro de WhatsApp e Google Maps neste anúncio.
- 2027-01-01 · Roger · Para a capa de Ano Novo no estilo do Natal, gerar primeiro a ilustração no Nano Banana pelo Gemini no Chrome e depois montar a peça única animada no Criador de Carrossel.
