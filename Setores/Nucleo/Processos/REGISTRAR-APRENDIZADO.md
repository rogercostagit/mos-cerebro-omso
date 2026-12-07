---
tipo: processo
setor: nucleo
dono:
automacao: total
modulo: nucleo/cerebro
---

# Registrar aprendizado

## Objetivo
Nenhuma correção se repete.

## Gatilho
A pessoa corrige qualquer coisa que um agente fez (“não fala assim”, “essa cor não”, “esse horário é ruim”).

## Passo a passo
1. **[IA]** Aplicar a correção na peça.
2. **[IA]** Decidir onde a regra vale:
   - só para um processo → seção “Aprendizados” do processo em `Setores/<Setor>/Processos/`;
   - para a empresa inteira → `Memoria/aprendizados.md`;
   - para **todas** as empresas → propor mudança no módulo do framework (não mudar sozinho).
3. **[IA]** Escrever a regra numa linha: `- AAAA-MM-DD · <área> · <regra> (pedido por <pessoa>)`, mais nova no topo.
4. **[IA]** Dizer à pessoa, em uma linha, a regra registrada.

## Aprendizados
