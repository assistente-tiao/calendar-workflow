# Discord flow — Calendar Workflow

## Requests supported
- resumo da agenda de hoje
- resumo do que resta hoje
- resumo dos próximos 7 dias
- checar conflitos
- sugerir onde um novo evento deve ser criado

## Operational commands (current)
- `python3 -m calendar_workflow.cli briefing`
- `python3 -m calendar_workflow.cli today`
- `python3 -m calendar_workflow.cli sources`
- `python3 -m calendar_workflow.cli route "Leticia em Curitiba"`
- `python3 -m calendar_workflow.cli checkpoint`

## Creation flow
1. Usuário manda texto natural.
2. Sistema classifica o evento.
3. Sistema sugere destino: Outlook, iCloud ou confirmação obrigatória.
4. Se houver ambiguidade de contexto familiar/trabalho, perguntar explicitamente.
5. Só depois integrar a escrita real.
