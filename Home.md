# Home

## Memória
- [[empresa]] · [[pessoas]] · [[aprendizados]]
- [[tom-de-voz]] · [[identidade-visual]] · [[nicho-e-concorrentes]]
- Banco de mídia: [[Midia/INDICE|imagens da empresa]]

## Setores
- Marketing: `Setores/Marketing/` — [[Setores/Marketing/AGENTS|regras do setor]]

## Aguardando aprovação

Com o plugin **Dataview** do Obsidian (opcional), esta lista se monta sozinha:

```dataview
TABLE tipo, file.folder AS pasta, file.mtime AS atualizado
FROM "Setores"
WHERE status = "aguardando-aprovacao"
SORT file.mtime DESC
```

Sem o plugin: procure no Obsidian por `status: aguardando-aprovacao`.

## Tarefas abertas

```dataview
TABLE dono, prazo, status
FROM "Tarefas"
WHERE status != "concluida"
SORT prazo ASC
```

## Reuniões recentes

```dataview
LIST FROM "Reunioes" SORT file.name DESC LIMIT 5
```
