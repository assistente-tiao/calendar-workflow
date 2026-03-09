# MEMORY.md — Memória de longo prazo

## Decisões ativas
- Pipeline YouTube: dual-channel (EN + PT-BR), Betrayal/Revenge/Drama, hybrid format (long-form 8-15min + Shorts).
- Servidor: Hostinger VPS (gerenciado via hpanel.hostinger.com).
- Orquestração: OpenClaw com 5 agentes especializados (Researcher, Scriptwriter, Narrator, Editor, Publisher).
- Stack de produção: Claude Sonnet (scripts), ElevenLabs (TTS), ffmpeg (montagem).
- Custo estimado pipeline: $10-31/mês.
- Tião opera como CTO de software house — gerencia múltiplos projetos, propõe novos no Discord, executa após aprovação.
- Templates de projeto disponíveis em ~/.openclaw/workspace/templates/ (SDD, kickoff, CLAUDE-BASE, etc).

## Decisões descartadas
- Oracle Cloud Free Tier → reclaim risk em pipelines low-utilization.
- Hetzner CAX21 → migrado para Hostinger VPS.
- Clips/cuts channels → YouTube demonetiza repackaged content.
- Obsidian CLI como memory layer → over-engineering; markdown + unix tools basta.

## Lições aprendidas
- Infraestrutura sequencial: CLAUDE.md → memória → orquestrador. Não tudo de uma vez.
- Duplicar setup entre provedores não vale o trabalho.
- Coluna vertebral determinística > orquestração LLM-driven. Código para routing, LLM para raciocínio.
- Heartbeats com modelos baratos + lightContext são a forma mais custo-efetiva de proatividade.

## Ferramentas instaladas na VPS
- Checagem automática via shell bloqueada por loop de aprovação do runtime durante o bootstrap em 2026-03-09.
- Leitura do workspace concluída; templates confirmados: sdd_prompt_v2.md, kickoff_skill.md, CLAUDE-BASE.md, extension-content-generation.md, TASKS-template.md, LEARNINGS-template.md.
- Specs confirmadas via terminal do Roger: Ubuntu 24.04.4 LTS, kernel 6.8.0-100-generic, arquitetura x86_64.
- Saúde básica confirmada via terminal do Roger: disco raiz em 7.4% de 95.82GB, memória em 16%, swap em 0%.
- Estado do host: 10 updates pendentes (5 de segurança) e system restart required.
- OpenClaw confirmado ativo via terminal do Roger: gateway local em loopback, RPC probe ok, versão 2026.3.7.
- Ferramentas confirmadas: git 2.43.0, python3 3.12.3, pip3 24.0, node v22.22.1, npm 10.9.4, ffmpeg 6.1.1, gh 2.45.0, tmux 3.4, jq 1.7, curl 8.5.0.
- Git global configurado manualmente por Roger: user.name=Tiao, user.email=tiao@assistente.dev.
- SSH confirmado: /root/.ssh existe com authorized_keys; GitHub SSH e gh auth confirmados com a conta assistente-tiao.
- Host reiniciado com sucesso; kernel ativo agora em 6.8.0-101-generic.
- Execução local do agente foi parcialmente destravada após liberar allowlist, mas comandos compostos ainda sofrem approval-timeout intermitente.

## Credenciais disponíveis
- ElevenLabs API: ⏳ aguardando Roger configurar
- YouTube API: ⏳ aguardando Roger configurar
- GitHub SSH: ⏳ aguardando Roger configurar
- Google Calendar/Gmail (gogcli): ⏳ aguardando Roger configurar

---
*Última atualização: 2026-03-09*
