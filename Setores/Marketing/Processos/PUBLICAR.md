---
tipo: processo
setor: marketing
dono:
automacao: parcial
modulo: marketing/publicacao
horarios: { ter: "12:00", qui: "19:00", sab: "10:00" }   # PROVISÓRIOS: trocar pelos "períodos mais ativos" do Instagram
frequencia: { total: 3, carrossel: 2, reels: 1 }          # por semana (definido por Roger em 2026-12-11)
---

# Publicar

## Objetivo
Publicar com constância, no melhor horário, sem nada sair sem aprovação.

## Gatilho
Peças e réplicas aprovadas; toda semana (calendário).

## Passo a passo
1. **[IA]** Listar o que está aprovado e ainda não tem publicação.
2. **[IA]** Montar `Calendario-AAAA-MM.md` da semana nos horários do cabeçalho, alternando formatos.
3. **[IA]** Para cada publicação: legenda final (tom de voz, gancho na primeira linha, CTA, palavra-chave de isca se houver, hashtags), arquivos (no carrossel com slides em vídeo, o MP4 no lugar do PNG de mesmo número), horário → `Publicacoes/…md` com `status: aguardando-aprovacao`.
4. **[Pessoa · aprova]** Calendário e publicações.
5. **[Pessoa ou IA com permissão]** Agendar no Meta Business Suite (e nas outras redes).
6. **[IA]** `status: agendado`; depois da data, conferir e marcar `publicado` com o link.
7. **[IA]** Uma semana depois: anotar curtidas, comentários, salvamentos, alcance no arquivo (vira insumo para Referências e Tráfego).

## Aprendizados
