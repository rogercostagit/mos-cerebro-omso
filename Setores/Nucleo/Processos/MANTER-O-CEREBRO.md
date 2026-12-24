---
tipo: processo
setor: nucleo
dono:
automacao: parcial
modulo: nucleo/cerebro
---

# Manter o cérebro

## Objetivo
Que tudo o que a empresa sabe e faz esteja escrito, atualizado e encontrável, para pessoas e agentes.

## Gatilho
Toda sessão de trabalho; toda reunião; todo processo novo.

## Passo a passo
1. **[IA]** No começo da sessão: ler `AGENTS.md`, `Memoria/empresa.md`, `Memoria/aprendizados.md`.
2. **[IA]** Processo novo: criar `Setores/<Setor>/Processos/NOME-DO-PROCESSO.md` a partir de `Templates/processo.md` (objetivo, dono, gatilho, passo a passo, aprovações, erros, potencial de automação).
3. **[IA]** Reunião: ata em `Reunioes/AAAA-MM-DD-assunto.md`; cada tarefa vira nota em `Tarefas/` com dono e prazo.
4. **[Pessoa · confirma]** Estrutura nova (pasta, setor) só depois do ok.
5. **[IA]** Fim da sessão: `node scripts/marketing-os.mjs salvar "<o que mudou>"`.

## Revisão mensal
1. **[IA]** Listar tarefas atrasadas, processos sem dono, aprendizados repetidos.
2. **[IA]** Sugerir os 3 processos mais fáceis de automatizar, do mais simples ao mais complexo, e o que cada um exigiria da pessoa.

## Onde pode dar errado
- Informação nova dita no chat e não gravada.
- Processo escrito “de cabeça” pela IA, sem a pessoa validar.

## Aprendizados
