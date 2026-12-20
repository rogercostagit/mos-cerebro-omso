---
tipo: video
status: aprovado                   # Roger no chat, 2026-12-20: "Aprovado"
formato: reels
bruto: "C:/Users/Roger Costa/Documents/Gravações de som/Gravando (27).m4a"
render: "site-por-assinatura.mp4"   # nesta pasta, fora do git
thumbnail: "capa.png"
legenda: sim                       # a frase do alto, palavra por palavra (padrão do estilo sistema)
palavra_chave: ""
baseado_em: "[[reels-sistema]]"
---

# Reels: site por assinatura (R$ 97/mês)

Projeto: `~/mos-videos/reels-site-assinatura/` (estilo [[reels-sistema]]). Áudio só de voz, todo em motion.

## Cortes
- Gravação limpa, sem repetição. Só saem os silêncios: 64,5 s → 56,7 s de voz. Vídeo final ≈ 58,5 s (2 s de respiro no fim).
- Correções da transcrição na tela: "no mar" → "no ar", "Hostedagem" → "Hospedagem", "Preciso ou jogam mais?" → "Precisou de algo a mais?", "link da Bill" → "link da bio".

## Estilo
- Fundo alternando escuro (#0E0E0E) e claro (branco com textura leve), os dois com o campo de pixels de 120 px bem suave.
- Albert Sans 300; destaque da frase em Fraunces itálico (#A5B4FC no escuro, #3730A3 no claro). Status do cabeçalho em mono, barra de progresso do Reels inteiro em roxo.
- **Transição de pixels:** na troca de cena, os blocos de 120 px cobrem a tela numa onda (na cor da próxima cena) e se desfazem revelando a cena nova (~0,6 s).
- Ícones em vidro (glassmorphism, igual aos carrosséis do estilo 1) em SVG, animados, em caixas iguais.
- Referências reais: site da Eleprotech Auto e da Fabiane Grance em navegador/celular.

## Plano de motions
| # | Tempo | Cena (fundo) | Frase em destaque | Objeto na tela |
|---|---|---|---|---|
| 1 | 0,0–3,6 | `// o problema` (escuro) | concorrente | Busca do Google digitando "mecânica perto de mim"; resultados sobem, o 1º é "Concorrente Auto" e "Sua empresa" fica apagada lá embaixo, sem site. |
| 2 | 3,6–8,8 | `// antes de comprar` (claro) | confiar | Celular com a busca; abre um navegador com "site não encontrado"; ícone de vidro de escudo com "?" balançando. |
| 3 | 8,8–16,4 | `// a dor de cabeça` (escuro) | dor de cabeça | 3 caixas de vidro entram no tempo da fala: orçamento alto (recibo com seta subindo), prazo que não chega (calendário com dias riscados), ninguém pra ajustar (conversa "visto por último há 3 meses"). |
| 4 | 16,4–24,9 | `// a solução` (claro) | site por assinatura | Logo omeusite.online; 3 passos que acendem: escolhe o modelo (3 miniaturas, uma selecionada), manda as informações (formulário preenchendo), no ar (site da Fabiane no navegador + ponto verde "no ar" + contador "48 h"). |
| 5 | 24,9–27,2 | `// incluso` (escuro) | inclusos | 2 ícones de vidro iguais: hospedagem e suporte, cada um com check. |
| 6 | 27,2–33,4 | `// você no controle` (claro) | painel simples | Painel do site trocando um título digitando ("Realce da sua essência" → texto novo) e a foto; depois balão de WhatsApp "Pode trocar o horário de sábado?" → "Feito ✓". |
| 7 | 33,4–38,0 | `// quanto custa` (escuro) | 97 reais | Contador R$ 0 → 97 /mês com brilho; pílula "÷ 30 dias = R$ 3,23 por dia". |
| 8 | 38,0–45,9 | `// instalação` (claro) | plano anual | Recibo "Taxa de instalação R$ 197 · uma vez só"; chave mensal/anual vira para anual, R$ 197 é riscado e vira R$ 0; carimbo "instalação grátis". |
| 9 | 45,9–51,9 | `// sem susto` (escuro) | a gente cuida | Chips "orçamento surpresa" e "refém de quem fez" riscados; depois 2 cards: "você cuida" (ícone de loja) e "a gente cuida" (logo). |
| 10 | 51,9–58,5 | `// comece agora` (claro) | no ar | Perfil @omeusite.online com o link da bio; cursor clica, abre o card do plano Template Fixo R$ 97/mês, clica em "Escolher"; carimbo "no ar essa semana". |

Som: trilha baixa (−30 LUFS), efeitos secos na troca de pixels, nos carimbos, no contador e nos cliques. Voz −14 LUFS.

## Aprovação
- [x] Plano aprovado pelo Roger (2026-12-20, "Pode montar")
- [x] Vídeo aprovado pelo Roger (2026-12-20, v3)

## Notas da edição (v1)
- Na cena 6, as fotos do painel são do próprio site da Fabiane (`hero.jpg` → `make-e-penteado.jpg`).
- Prints dos sites tirados do `public/` de cada um (Fabiane no navegador da cena 4).

## v2 (2026-12-20, ajustes do Roger)
- Cabeçalho alinhado, transição de pixels mais lenta, celular no centro, balão no tamanho do texto, seta e X centralizados.
- Criação R$ 3.000; maiúsculas nos rótulos; chave "anual" em roxo; carimbos retos e centralizados; logo em vidro na cena 9.
- Pausas de 1,3 s depois de "inclusos" e de "por dia" (cenas 5 e 7 ficam mais na tela). Vídeo: 61,2 s.

## v3 (2026-12-20)
- Cena 8: no clique em "anual", o R$ 197 sobe e some, e o R$ 0 verde (58 px) entra no lugar (sem risco).

## Capa
`capa.png`: fundo escuro de pixels, "Seu site no ar por *R$ 97* por mês", ícones de vidro (site no ar, hospedagem, suporte) e o carimbo "Instalação grátis no anual", tudo no meio 3:4.

## Sugestão de legenda do post (vai para o /publicar)
Seu cliente procurou sua empresa no Google e achou o concorrente?
Com o site por assinatura da omeusite.online, a gente coloca seu site no ar em até 48 horas, com hospedagem e suporte inclusos.
R$ 97 por mês. Instalação de R$ 197, uma vez só, e grátis no plano anual.
Você cuida do negócio. A gente cuida do seu site.
Conheça os planos no link da bio.
