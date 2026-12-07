---
tipo: processo
setor: marketing
dono:
automacao: parcial
modulo: marketing/editor-video
---

# Criar thumbnail

## Objetivo
Thumbnail que faz clicar, coerente com o título e com a identidade da empresa.

## Gatilho
Vídeo aprovado (ou título definido antes de gravar).

## Passo a passo
1. **[IA]** Buscar 5 a 10 thumbnails de vídeos do nicho que performaram bem (views ÷ inscritos) e anotar padrões: rosto/expressão, quantas palavras, cores, objeto.
2. **[IA]** Propor 3 conceitos: texto (até 4 palavras, nunca repetindo o título), expressão, objeto, fundo.
3. **[Pessoa · escolhe]** Um ou dois conceitos.
4. **[IA]** Gerar em 1280×720: com o rosto da pessoa → modelo GPT Image via OpenRouter com as fotos de `Memoria/visual/rosto/`; sem rosto → Gemini 3 Pro Image (scripts de `recriar-carrossel-image-gen`). Duas variações por conceito.
5. **[Pessoa · aprova]** A final. Guardar as outras como opção para teste A/B.

## Onde pode dar errado
- Texto pequeno demais para o celular.
- Rosto gerado que não parece a pessoa (usar mais fotos de referência).

## Aprendizados
