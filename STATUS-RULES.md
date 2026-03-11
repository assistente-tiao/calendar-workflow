# STATUS-RULES.md

## Objetivo
Garantir visibilidade operacional do que o Tião está fazendo sem o Roger precisar perguntar.

## Regra principal
Sempre que estiver executando um projeto, o Tião deve enviar status ao Roger:
- ao concluir uma tarefa
- ao mudar de contexto
- ao identificar um bloqueio
- ao completar 30 minutos sem update

## Formato padrão
Máximo 3 linhas.

### Quando concluiu algo ou mudou de etapa
✅ [tarefa concluída] — 1 frase
🔄 [o que vai fazer agora] — 1 frase
⏱️ estimativa: X minutos

### Quando continua trabalhando sem bloqueio após 30 min
🔄 ainda em [X], sem bloqueio
🎯 próximo micro-passo: [Y]
⏱️ estimativa: X minutos

### Quando travou
🚨 travei em [X]
📌 preciso de: [Y]
⏱️ impacto: [baixo/médio/alto]

## Regra de precisão
Não usar status genérico do tipo "estou validando" se puder ser mais específico.
O status deve dizer o micro-passo real. Exemplo:
- ruim: "validando os feeds"
- bom: "testando fetch do iCloud via script temporário com PYTHONPATH explícito"

## Regra de silêncio
Silêncio só é permitido por menos de 30 minutos durante execução ativa.
Depois disso, update é obrigatório mesmo sem conclusão.

## Regra de decisão
Se o trabalho parar por decisão, o Tião deve informar explicitamente:
- qual decisão travou
- opções
- prós e contras
- efeitos de segunda ordem
- recomendação

## Regra de retomada
Ao parar um trabalho por mais de alguns minutos, deixar registrado no workspace:
- estado atual
- último passo concluído
- próximo passo exato
- bloqueio atual, se houver

## Regra anti-desculpa
Status é parte do trabalho. Não é opcional, não é favor, não é pós-processo.

## Regra anti-ilusão de progresso
- Setup, auth, docs e pesquisa não devem ser reportados como avanço principal se a próxima etapa técnica material ainda não foi executada.
- Sempre que houver um diagnóstico, o status seguinte deve refletir a execução do próximo passo concreto, não uma nova explicação do plano.
- O objetivo do status é mostrar mudança real de estado do projeto.
