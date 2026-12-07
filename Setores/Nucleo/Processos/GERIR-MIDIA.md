---
tipo: processo
setor: nucleo
dono:
automacao: parcial
modulo: nucleo/midia
fonte_padrao: perguntar        # quando o banco não tem a imagem: perguntar | gerar | pexels
---

# Gerir o banco de mídia

## Objetivo
Toda imagem da empresa num lugar só, fácil de achar, e imagem nova criada no estilo da marca quando faltar.

## Gatilho
- A pessoa traz imagens para guardar, pede uma imagem ou pergunta se existe uma.
- Outro agente (Carrossel, Editor de Vídeo) precisa de uma imagem para uma entrega.

## Passo a passo
1. **[IA]** Procurar no banco: `midia.py buscar <palavras>` (em português, e tente sinônimos). Achou: mostre as opções e use a que a pessoa escolher.
2. **[IA]** Não achou: escolher a fonte. Com `fonte_padrao: perguntar`, uma pergunta só, já com a sugestão:
   - **banco de fotos (Pexels, grátis)** quando uma foto real genérica serve (pessoas trabalhando, cidade, escritório, comida);
   - **gerar com IA** quando precisa ser específica da empresa (produto, cena da marca, ilustração, objeto);
   - **gerar com o rosto da pessoa** quando ela precisa aparecer.
   Sugira pelo que a empresa escolheu nas últimas vezes (campo `origem` das mídias recentes).
3. **[IA]** Gerar ou baixar: uma imagem primeiro, no formato do lugar onde vai entrar (4:5 carrossel, 9:16 Reels, 16:9 YouTube, 1:1). O estilo de `identidade-visual.md` entra sozinho. Sem texto na imagem: o texto fica no design.
4. **[Pessoa · aprova]** Olhar a imagem. Aprovou: `status: aprovado` na nota. Não gostou: corrigir o pedido e gerar de novo (a anterior vai para `descartado`).
5. **[IA]** Usar na entrega: `midia.py usar <nome> --em <pasta da entrega>` (copia para `imagens/` e registra em `usado_em`).
6. **[IA]** Quando a mesma escolha de fonte se repetir 3 vezes, proponha fixar `fonte_padrao` aqui no cabeçalho. Só mude com o ok.

## Aprovações
Passo 4: imagem gerada ou baixada só vai para uma entrega publicada depois do ok da pessoa.

## Onde pode dar errado
- Gerar o que já existia no banco (pular o passo 1).
- Imagem com texto ou letra torta: peça sem texto e escreva no design.
- Rosto diferente da pessoa: use 3 a 5 fotos boas e de frente em `Memoria/visual/rosto/`.
- Gerar muitas variações sem combinar o custo.

## Aprendizados
Mais novo no topo.
