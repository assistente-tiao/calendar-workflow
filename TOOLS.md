# TOOLS.md — Ambiente e ferramentas

## Infraestrutura
- **Servidor:** Hostinger VPS (gerenciado via hpanel.hostinger.com)
- **OS:** Ubuntu (verificar arch no bootstrap)
- **Uso:** Pipeline YouTube + serviços de suporte

## Canais
- **Discord:** Canal principal de comunicação com o Roger
- **Telegram:** Backup e notificações do pipeline YouTube

## Integrações
- **GitHub:** Repos do projeto, PRs, issues (github.com/roliveira17)
- **Google Calendar:** Agenda pessoal do Roger
- **Gmail:** Email pessoal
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
- hostinger-vps → [IP a configurar], user: [a definir]

## Notas
- Budget total: ~$50/mês (tudo incluso: APIs, servidor, ferramentas)
- ElevenLabs tier gratuito ou starter — monitorar consumo de caracteres
