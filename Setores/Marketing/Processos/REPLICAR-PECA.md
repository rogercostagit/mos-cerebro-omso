---
tipo: processo
setor: marketing
dono:
automacao: parcial
modulo: marketing/replicador
redes: [instagram]             # redes onde a empresa está
---

# Replicar peça

## Objetivo
Cada peça aprovada aparece em todas as redes da empresa, no formato certo de cada uma.

## Gatilho
Carrossel ou vídeo com `status: aprovado`.

## Passo a passo
1. **[IA]** Ler a peça aprovada e o tom de voz.
2. **[IA]** Para cada rede da lista: adaptar texto, formato e mídia (tabela de redes da skill).
3. **[IA]** Gravar `replicas/<rede>.md` com `status: aguardando-aprovacao`.
4. **[Pessoa · aprova]** Cada réplica.
5. A Publicação agenda as aprovadas.

## Por rede
Diferenças de tom desta empresa por rede (ex.: “LinkedIn: primeira pessoa, sem gíria”).

## Aprendizados
