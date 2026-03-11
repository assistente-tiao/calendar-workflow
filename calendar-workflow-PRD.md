# PRD — Calendar Workflow

## Objetivo
Consolidar múltiplas agendas do Roger em uma camada operacional única no Tião, com leitura de Outlook, Google Calendar da Cora e iCloud família, além de criação assistida de eventos em um calendário Google central com baixo erro.

## Problema
Hoje os compromissos estão espalhados em múltiplas fontes:
- Outlook pessoal
- Google Calendar da Cora
- iCloud família

Isso dificulta visão consolidada, detecção de conflitos, planejamento semanal e registro correto de eventos.

## Princípio
Ler tudo. Escrever em um lugar só. Aprender com uso.

## Nova arquitetura
### Fonte da verdade de escrita
- Google Calendar da conta `assistente.tiao@gmail.com`
- calendário principal do projeto: **Tião Calendar**

### Fontes de leitura
- Outlook pessoal via ICS publicado
- Google Calendar da Cora via ICS
- iCloud família via webcal publicado

### Escrita no MVP
- tudo novo nasce no **Tião Calendar**
- eventos familiares podem incluir a Letícia por invite
- trabalho exige confirmação antes de criar qualquer evento derivado

### Fora do MVP
- escrita direta em Outlook
- escrita direta em iCloud
- sync bidirecional entre calendários
- cancelamento ou remarcação automática

## Interfaces
- Entrada: Discord em linguagem natural
- Saídas:
  - briefing diário às 7h
  - resumo do dia e próximos 7 dias
  - alertas de conflito
  - criação assistida de eventos no Google
  - lembretes via Discord

## Regras de roteamento
### Google sem invite
Destino padrão para:
- médico
- compromissos pessoais
- amigos
- festas
- tarefas externas pessoais
- itens sem coordenação familiar explícita

### Google + invite Letícia
Destino para eventos com coordenação familiar / Letícia, especialmente:
- aniversários
- família
- sogro/sogra
- Jacareí
- praia
- viagens internacionais
- eventos do tipo "Leticia em Curitiba"
- eventos do tipo "Roger na Kaszek"
- itens que sinalizem ausência, deslocamento ou indisponibilidade entre o casal

### Trabalho
- sempre pedir confirmação antes
- nunca criar diretamente no calendário da Cora no MVP

### Ambiguidade
No começo, o Tião deve perguntar mais. Exemplo:
- "isso vai no Tião Calendar com invite da Letícia ou sem invite?"

Depois, reduzir perguntas conforme aprender padrões do Roger.

## Categorias
- trabalho
- pessoal
- família
- viagem
- amigos
- festas
- outros

## Lembretes padrão
- trabalho: nenhum por padrão
- pessoal: 1 dia antes
- médico/saúde: 24h + 2h antes
- viagem: 1 semana antes + 24h antes
- família: 1 dia antes
- amigos/festas: 1 dia antes
- outros: 2h antes

## Briefing diário 7h
Formato recomendado:
- agenda do dia em ordem cronológica
- conflitos / sobreposições / janelas apertadas
- principais itens dos próximos 7 dias
- 1 alerta prático
- blocos `Busy` da Cora entram como ocupação, não como títulos detalhados

## Regras de segurança
O Tião nunca faz sem permissão explícita:
- cancelar evento
- mover evento
- adicionar convidados além da Letícia sem confirmação
- criar evento no calendário de trabalho
- gerar Meet/Zoom
- escrever em destino ambíguo sem perguntar no começo

## Arquitetura
### Componentes
1. Calendar Ingest
   - Outlook ICS
   - Cora ICS
   - iCloud webcal
2. Normalizer
   - formato comum de eventos
3. Conflict Engine
   - sobreposição e indisponibilidade
4. Router
   - decide Google sem invite, Google + invite Letícia, ou confirmação obrigatória
5. Google Writer
   - cria eventos no Tião Calendar
6. Discord Interface
   - recebe linguagem natural e responde
7. Memory Layer
   - aprende padrões com correções do Roger

## Ordem de implementação atual
### Fase 1 — Consolidação de leitura
- conectar Outlook ICS
- conectar Cora ICS
- conectar iCloud webcal
- normalizar eventos
- listar agenda consolidada

### Fase 2 — Inteligência operacional
- detecção de conflitos
- resumo do dia
- visão dos próximos 7 dias
- briefing das 7h

### Fase 3 — Escrita assistida em Google
- autenticar `gws` com `assistente.tiao@gmail.com`
- usar `Tião Calendar` como fonte da verdade
- criar eventos no Google
- adicionar invite da Letícia quando aplicável
- perguntar quando houver ambiguidade

### Fase 4 — Aprendizado
- registrar correções
- reduzir perguntas
- melhorar roteamento

## Risco principal
O maior risco é semântico: a agenda do Roger carrega significado contextual que precisa ser aprendido com uso, e não só inferido por nome de evento.

## Critério de pronto
- leitura consolidada funcionando
- briefing real útil
- conflitos coerentes
- criação real em Google funcionando
- invite da Letícia funcionando quando aplicável
- trabalho continua com confirmação
- testes e smoke tests passando
