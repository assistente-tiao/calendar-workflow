# TOOLS.md — Ambiente e ferramentas

## Infraestrutura
- **Servidor:** Hostinger VPS (gerenciado via hpanel.hostinger.com)
- **OS:** Ubuntu (verificar arch no bootstrap)
- **Uso:** Pipeline YouTube + serviços de suporte

## Canais
- **Discord:** Canal principal de comunicação com o Roger
- **Telegram:** Backup e notificações do pipeline YouTube

## Integrações
- **GitHub (Tião):** github.com/assistente-tiao — conta própria do agente
- **GitHub (Roger):** github.com/roliveira17 — repos do Roger
- **Gmail (Tião):** assistente.tiao@gmail.com
- **Google Calendar:** Agenda pessoal do Roger
- **Gmail (Roger):** Email pessoal do Roger
- **ElevenLabs:** TTS para narração dos vídeos
- **YouTube API:** Upload e gerenciamento de vídeos

## CLI Tools
- **gogcli:** Google Workspace (Calendar, Gmail, Drive) via CLI
- **ffmpeg:** Edição e montagem de vídeo
- **gh:** GitHub CLI (repos, PRs, issues, projects)
- **ssh:** Acesso ao servidor

## Templates de Projeto
Em `~/.openclaw/workspace/templates/`:
- **sdd_prompt_v2.md** — Metodologia SDD para planejamento interativo
- **kickoff_skill.md** — Protocolo de inicialização de projetos (PRD → scaffolding)
- **CLAUDE-BASE.md** — Template base de CLAUDE.md para cada repo
- **extension-content-generation.md** — Extensão para projetos de vídeo/conteúdo
- **TASKS-template.md** — Formato padrão de TASKS.md por projeto
- **LEARNINGS-template.md** — Formato padrão de LEARNINGS.md por projeto

## SSH Hosts
- hostinger-vps → srv1301795, user: root


## VPS — Specs confirmadas (2026-03-09)
- OS: Ubuntu 24.04.4 LTS, kernel 6.8.0-101-generic, x86_64
- Disco: 95.82GB (uso ~7.4%)
- Ferramentas: git 2.43.0, python3 3.12.3, pip3 24.0, node v22.22.1, npm 10.9.4, ffmpeg 6.1.1, gh 2.45.0, tmux 3.4, jq 1.7, curl 8.5.0
- Git global: user.name=Tiao, user.email=tiao@assistente.dev
- SSH: /root/.ssh com authorized_keys; GitHub SSH + gh auth com conta assistente-tiao

## Notas
- Budget total: ~$50/mês (tudo incluso: APIs, servidor, ferramentas)
- ElevenLabs tier gratuito ou starter — monitorar consumo de caracteres
