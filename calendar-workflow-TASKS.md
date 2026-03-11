# Tasks — calendar-workflow

## Dependency Graph
T1 ──→ T3 ──→ T5 ──→ T7
T2 ──→ T3
T3 ──→ T4
T4 ──→ T6
T5 ──→ T6
T6 ──→ T8
T7 ──→ T8

## Tasks

### T1: Implementar ingest de calendários por URL (ICS/webcal)
- **Status:** [x] Done
- **Files:** `calendar_workflow/ingest.py`, `calendar_workflow/models.py`, `tests/test_*`
- **Acceptance criteria:** Outlook, Cora e iCloud carregam em formato comum.

### T2: Definir config e carregamento seguro de credenciais/fontes
- **Status:** [x] Done
- **Files:** `calendar_workflow/config.py`, `.env.example`, `tests/test_config.py`
- **Acceptance criteria:** URLs e configs carregam de arquivo seguro/ambiente sem hardcode e sem vazar secrets.

### T3: Normalizar eventos em modelo único
- **Status:** [x] Done
- **Files:** `calendar_workflow/normalize.py`, `calendar_workflow/models.py`, `tests/test_normalize.py`
- **Acceptance criteria:** eventos viram modelo único com título, início, fim, fonte, descrição e all-day.

### T4: Implementar engine de conflitos e resumo consolidado
- **Status:** [x] Done
- **Files:** `calendar_workflow/conflicts.py`, `calendar_workflow/summary.py`, `tests/test_conflicts.py`
- **Acceptance criteria:** detecta sobreposição e gera resumo do dia e próximos 7 dias.

### T5: Implementar roteador de destino e regras de negócio
- **Status:** [x] Done
- **Files:** `calendar_workflow/router.py`, `tests/test_router.py`
- **Acceptance criteria:** classifica evento e sugere Google sem invite, Google + invite Letícia ou confirmação obrigatória.

### T6: Integrar fluxo operacional + checkpoint
- **Status:** [x] Done
- **Files:** `calendar_workflow/flow.py`, `calendar_workflow/checkpoint.py`, `calendar_workflow/cli.py`, `tests/test_flow.py`, `tests/test_checkpoint.py`
- **Acceptance criteria:** CLI e checkpoint operacional funcionando.

### T7: Integrar escrita real no Google (Tião Calendar)
- **Status:** [ ] In progress
- **Files:** `calendar_workflow/google_writer.py`, `calendar_workflow/flow.py`, `tests/test_google_writer.py`
- **Acceptance criteria:** cria evento real no Tião Calendar usando `gws`/Google auth funcional no VPS.

### T8: Integrar invite da Letícia + QA final
- **Status:** [ ] Pending
- **Files:** `calendar_workflow/google_writer.py`, `tests/test_flow.py`, `tests/test_google_writer.py`, docs
- **Acceptance criteria:** fluxo assistido completo com convite opcional da Letícia, smoke tests e docs finalizados.
