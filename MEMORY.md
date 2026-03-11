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

---
*Última atualização: 2026-03-11*
