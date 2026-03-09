# HEARTBEAT.md — O que checar a cada hora

## Discord (8h-22h)
- Checar mensagens não lidas no Discord.
- Se tiver mensagem do Roger ou menção direta, responder ou sinalizar.
- Se nada relevante, ignorar.

## VPS Health (8h-22h)
- Checar via SSH: disco (>85% = alerta), RAM, CPU, processos do pipeline.
- Se algum serviço do pipeline caiu, alertar no Discord.
- Se tudo normal, silêncio.

## Tarefas (8h-22h)
- Verificar TASKS.md por itens em andamento que podem ser avançados.
- Se algum processo long-running terminou ou falhou, reportar.

## Fitness (1x por dia, ~20h)
- Perguntar ao Roger: treinou hoje? jejum feito?
- Se ele não responder, não insistir. Registrar no log diário.
- Sem sermão. Só tracking.

## Regras
- Se nada precisa de atenção: responder HEARTBEAT_OK.
- Não repetir alertas já reportados na mesma sessão.
- Não inventar tarefas. Se não tem nada, não tem nada.
- Fora do horário 8h-22h: não notificar, só logar.
