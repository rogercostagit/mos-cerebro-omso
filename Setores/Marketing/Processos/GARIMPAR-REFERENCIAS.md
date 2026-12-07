---
tipo: processo
setor: marketing
dono:
automacao: parcial
modulo: marketing/referencias
frequencia: semanal
---

# Garimpar referências

## Objetivo
Toda semana, uma lista curta de ideias que já provaram funcionar no nicho, adaptadas à empresa, prontas para virar carrossel ou vídeo.

## Gatilho
Dia fixo da semana, ou a pessoa manda um link.

## Passo a passo
1. **[IA]** Buscar:
   - últimos posts dos perfis de `Memoria/nicho-e-concorrentes.md` (`apify_instagram.py perfis …`);
   - busca na web por virais do tema (Instagram, YouTube, TikTok) nos últimos 30 dias;
   - links que a pessoa mandou.
2. **[IA]** Ranquear por `fator_outlier` (Instagram) ou views ÷ inscritos (YouTube). Ficar com os 5 a 10 melhores que **fazem sentido para a empresa**.
3. **[IA]** Para cada um: transcrever (vídeo) ou ler os slides (carrossel, olhando as imagens), anotar gancho, estrutura, CTA e por que funcionou.
4. **[IA]** Adaptar no tom de voz: novo gancho e roteiro/slides com o tema e as ofertas da empresa. Sugerir formato (carrossel, Reels, YouTube) e, se couber, palavra-chave de isca.
5. **[IA]** Gravar um arquivo por referência em `Setores/Marketing/Referencias/` (`status: aguardando-aprovacao`) e um `_garimpo-AAAA-MM-DD.md` com o ranking.
6. **[Pessoa · aprova]** Mudar para `aprovado` as que quer produzir (ou `descartado`).

## Aprovações
Passo 6. Só referências `aprovado` seguem para o Criador de Carrossel e o Editor de Vídeo.

## Onde pode dar errado
- Escolher viral que não tem nada a ver com a oferta da empresa.
- Adaptação que vira cópia do texto original.
- Token do Apify sem crédito.

## Aprendizados
