---
tipo: processo
setor: marketing
dono:
automacao: total
modulo: marketing/direct-isca
worker: https://isca.omeusite.online  # endereço do Worker desta empresa (https://isca.<dominio> ou https://…workers.dev)
---

# Isca no Instagram

**Funil:** Carrossel → Comentário → Direct → Isca → Venda.

## Objetivo
Transformar comentário em lead: quem comenta a palavra-chave recebe o material por DM, desde que siga o perfil.

## Gatilho
Um post com CTA “comenta PALAVRA” vai ao ar.

## A pergunta de todo conteúdo novo
Ao criar **carrossel ou Reels**, a IA pergunta uma vez, logo no começo: **“Esse conteúdo vai entregar algum material (isca)?”** Se a pessoa já disse qual é o material, não pergunte de novo. Com sim, a IA monta o **pacote da isca inteiro** e mostra tudo junto para aprovar.

## Pacote da isca (a IA cria tudo)
| Peça | Onde fica |
|---|---|
| Palavra-chave: curta, rara, em maiúsculas (ex.: `GUIA`, `KIT7`) | `palavra_chave` do conteúdo e da isca |
| CTA: “comenta PALAVRA que eu te mando…” no último slide (carrossel) ou na fala final (Reels) | slide/roteiro e legenda |
| Material: o texto para copiar e/ou o link | `entrega_texto` / `entrega_link` da campanha |
| Resposta pública no comentário (3 variações, para não repetir) | automação, `respostas_publicas` |
| Mensagens da DM: primeira, pedido para seguir, entrega, lembrete | automação e corpo da isca |
| Página de captura (selo, título, descrição, 3 a 5 benefícios, rodapé) | modelo `paginas/captura.html` do módulo |
| Página de entrega (título, descrição, texto do material, botão) | modelo `paginas/entrega.html` do módulo |
| Links: captura `<worker>/c/<slug>`; entrega `<worker>/c/<slug>/m/<token>` (um token por lead, o Worker gera) | cabeçalho da isca |

O `<worker>` é o endereço do cabeçalho deste processo (o domínio da empresa, se configurado na instalação).

## Reels: roteiro com a palavra-chave
O Reels é gravado pela pessoa. A IA entrega o **roteiro** (gancho, desenvolvimento, CTA com a palavra-chave sugerida) e avisa: *“A palavra-chave sugerida é PALAVRA. Se falar outra na gravação, me diga, que eu troco a isca.”* Quando o vídeo chega, a IA **transcreve com o Whisper** e confere a fala com o roteiro: se a palavra dita for outra (ou o CTA mudou), ajusta a palavra-chave, a isca, a automação e a legenda antes de publicar, e conta o que mudou.

## Passo a passo
1. **[IA]** Ao criar o carrossel/Reels com isca: montar o pacote acima e gravar `Setores/Marketing/Iscas/<PALAVRA>.md` (`status: aguardando-aprovacao`).
2. **[Pessoa · aprova]** O pacote inteiro, de uma vez.
3. **[IA]** Com o ok: criar a campanha e a automação pela API do Worker (`POST /api/painel/campanhas` com `criar_automacao: true`, `conteudo` = pasta do carrossel/vídeo e `pagina` = os textos aprovados da página de captura: selo, destaque do título, benefícios, botão, rodapé; README do módulo). A automação nasce com as mensagens padrão: em seguida, troque pelas mensagens e respostas públicas aprovadas (`PUT /api/painel/automacoes/<automacao_id>`). O Worker serve as páginas pelo modelo de `paginas/` da empresa: confira abrindo o link da captura. O painel só mostra o que ficou ligado.
4. **[IA]** Antes de publicar o post: conferir que a automação está ativa (a Publicação não agenda sem isso).
5. **[Automático]** Comentário → resposta privada com botão → confere se segue → entrega o link (ou pede para seguir, até 3 vezes) → lembrete se não abrir.
6. **[IA]** Semanal: anotar no arquivo da isca quantos comentaram, receberam e clicaram (números do painel).

## Mensagens padrão (ajuste no tom da empresa)
- **Primeira:** “Oi! O material que você pediu está pronto. Toque no botão abaixo que eu te mando o link aqui.”
- **Não segue:** “Pra liberar o material, é só seguir o perfil e tocar em ‘Já segui’.”
- **Entrega:** “Aqui está: <link>”
- **Lembrete:** “Vi que você ainda não abriu o material. Está aqui: <link>”

## Próximo passo do funil (roadmap)
Lead que clicou → mensagem no WhatsApp com a oferta (módulo futuro).

## Onde pode dar errado
- Post publicado antes de a automação estar ativa.
- Palavra-chave comum demais (dispara em comentário sem intenção): usar código curto e raro.

## Aprendizados
