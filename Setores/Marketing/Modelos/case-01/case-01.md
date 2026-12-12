---
tipo: modelo
status: aguardando-aprovacao
estilo: case-01
formato: carrossel
tamanho: 1080x1350
baseado_em: "[[estilo-1]] (fundo escuro, fontes, cabeçalho e animação); criado a pedido do Roger em 2026-12-12"
motor: outro:svg+chrome (gerador em Python, usa o gerador do estilo 1)
---

# Case 01 · Novo cliente

> Para divulgar um cliente que entrou no ar. Quando o Roger pedir **"post de novo cliente"** ou **"carrossel case-01"** (nome dado pelo Roger em 2026-12-12), siga este arquivo.

## Slides (4, todos em vídeo de 6 s; último quadro = PNG)
1. **Capa** (`capa`): selo **"Novo cliente no ar"** com ponto verde; a borda verde mais clara do ponto fica piscando (o resto da capa parado). Site do cliente no navegador e, se houver `celular.png`, celular sobreposto à direita. Título centralizado: **nome do cliente** (Albert Sans 300 branca) + **"agora está no ar."** (Fraunces itálico, #A5B4FC). Apoio: o que o negócio faz + "Site novo, feito pela omeusite.online." Rodapé com símbolo, omeusite.online e "Sites por assinatura" **centralizados**, seta à direita.
2. e 3. **Seções do site** (`pagina`): cabeçalho com paginação, título com destaque, texto (frase forte em branco na 2ª linha) e navegador com um recorte 1440x860 da página inteira (ex.: serviços e valores; agendamento e sobre). O navegador sobe.
4. **CTA** (`cta`): símbolo da marca grande no centro, "omeusite.online" e "Sites por assinatura", título **"O próximo projeto | pode ser o seu."**, apoio "Conheça os planos em omeusite.online." e "Escolha seu plano →" com pincelada roxa. Logo aparece, pincelada se desenha.

## Antes de fazer
- Autorização do cliente para aparecer no perfil (anotar no arquivo do post).
- Nada inventado: o que o negócio faz e o que o site tem saem do próprio site do cliente. Plano só se o Roger confirmar.

## Capturas do site
Servir o site local (`py -3 -m http.server 8765` na pasta do site) e capturar com o Chrome headless, em `imagens/site-<cliente>/`:
- `site.png` 1440x860 (`--window-size=1440,860 --virtual-time-budget=6000`);
- `celular.png` 390x844: o Chrome não abre janela tão estreita, então abrir uma página com `<iframe width=390 height=844>` numa janela 600x844 com `--force-device-scale-factor=2` e recortar 780x1688;
- `pagina-inteira.png` 1440 de largura (janela 1440x4200); dela saem os recortes 1440x860 dos slides 2 e 3.
Para o site carregar no vídeo, trocar `site.png` pelas 4 camadas `fundo.jpg`, `header.png`, `titulo.png`, `aside.png`.

## Como usar
```python
sys.path.insert(0, '<...>/Modelos/case-01/gerador'); import novo_cliente as nc
nc.base.SLUG, nc.base.TOTAL = 'slug', 4
S = {'01': nc.capa(...), '02': nc.pagina(2, titulo, texto, SITE, 'servicos.png', 'Nome'), '03': nc.pagina(3, ...), '04': nc.cta(4)}
nc.render(S, PASTA)
nc.mp4(S, {'01': nc.ANIM_CAPA, '02': nc.ANIM_PAGINA, '03': nc.ANIM_PAGINA, '04': nc.ANIM_CTA}, PASTA)
```
Exemplo completo: [[novo-cliente-fabiane-grance]] (`Carrosseis/2026-12-12-novo-cliente-fabiane-grance/design/gerador/gerar.py`).

## Correções
- 2026-12-12 · Roger aprovou a capa e deu o nome case-01. Pediu: borda do ponto verde piscando, rodapé da capa centralizado, mais 2 slides com o resto do site e CTA final com o logo no centro ("o próximo projeto pode ser o seu").
