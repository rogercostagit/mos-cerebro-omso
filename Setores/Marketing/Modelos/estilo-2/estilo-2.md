---
tipo: modelo
status: aguardando-aprovacao
estilo: 2
formato: carrossel
tamanho: 1080x1350
baseado_em: "[[estilo-1]] (fundo escuro, fontes, cabeçalho e animação); criado a pedido do Roger em 2026-12-12"
motor: outro:svg+chrome (gerador em Python, usa o gerador do estilo 1)
---

# Estilo 2 · Novo cliente

> Para divulgar um cliente que entrou no ar. Quando o Roger pedir **"post de novo cliente"** ou **"carrossel no estilo 2"**, siga este arquivo.

## Capa (o que já existe)
- Selo no alto: pílula com ponto verde **"Novo cliente no ar"**.
- Site real do cliente num navegador escuro (barra com cadeado e o nome do cliente) e, se houver captura de celular, um celular sobreposto à direita.
- Título centralizado: **nome do cliente** (Albert Sans 300 branca) + **"agora está no ar."** (Fraunces itálico, #A5B4FC).
- Apoio em cinza: o que o negócio faz (fato do site do cliente) + "Site novo, feito pela omeusite.online."
- Rodapé com o autor (como a capa do estilo 1). Capa sempre parada (PNG).
- Demais slides, se houver: seguem o [[estilo-1]] (cards de vidro, vídeo do slide 3 em diante).

## Antes de fazer
- Autorização do cliente para aparecer no perfil (anotar no arquivo do post).
- Nada inventado: o que o negócio faz e o que o site tem saem do próprio site do cliente. Plano só se o Roger confirmar.

## Capturas do site
Servir o site local (`py -3 -m http.server 8765` na pasta do site) e capturar com o Chrome headless, em `imagens/site-<cliente>/`:
- `site.png` 1440x860 (`--window-size=1440,860 --virtual-time-budget=6000`);
- `celular.png` 390x844: o Chrome não abre janela tão estreita, então abrir uma página com `<iframe width=390 height=844>` numa janela 600x844 com `--force-device-scale-factor=2` e recortar 780x1688;
- `pagina-inteira.png` 1440 de largura, para outros slides.
Para o site carregar no vídeo, trocar `site.png` pelas 4 camadas `fundo.jpg`, `header.png`, `titulo.png`, `aside.png`.

## Como usar
```python
sys.path.insert(0, '<...>/Modelos/estilo-2/gerador'); import novo_cliente as nc
nc.base.SLUG, nc.base.TOTAL = 'slug', 1
S = {'01': nc.capa('Nome do cliente', 'imagens/site-cliente', 'O que faz, em uma frase. | Site novo, feito pela omeusite.online.')}
nc.render(S, PASTA)
```
Exemplo completo: [[novo-cliente-fabiane-grance]] (`Carrosseis/2026-12-12-novo-cliente-fabiane-grance/design/gerador/gerar.py`).

## Correções
- (a empresa acrescenta aqui)
