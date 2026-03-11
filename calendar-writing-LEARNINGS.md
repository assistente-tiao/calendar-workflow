# Calendar Writing — Learnings

## Objetivo deste arquivo
Evitar repetir erros de execução, diagnóstico e processo durante a implementação da escrita real.

## Learnings confirmados

### 1. Não insistir em pureza de ambiente
A `.venv` ficou inconsistente no runtime do OpenClaw. O caminho pragmático com Python do host funcionou melhor.

**Regra:** se o host Python estiver funcionando, usar o host Python. Não perder tempo tentando purificar a venv no meio da entrega.

### 2. Validar uma fonte por vez
Misturar Outlook + Cora + iCloud em um único teste atrapalhou o diagnóstico.

**Regra:** isolar uma fonte por vez até ter sucesso ou erro inequívoco.

### 3. Busy da Cora é sinal de ocupação, não ruído puro
Os eventos `Busy` não devem aparecer como agenda detalhada, mas precisam contar para disponibilidade/conflito.

**Regra:** esconder `Busy` no briefing, manter `Busy` na lógica de ocupação.

### 4. Status é parte do trabalho
As falhas mais graves não foram só técnicas; foram de visibilidade e execução sem reporte.

**Regra:** reportar a cada 30 min, ao concluir tarefa, ao mudar de contexto e ao travar. Sem exceção.

### 5. Não usar discussão como substituto de execução
Houve tempo demais gasto em meta-discussão.

**Regra:** depois que a regra/decisão estiver clara, executar imediatamente o próximo passo material.

### 6. Browser automation em Outlook/iCloud era possível, mas não era o caminho mais simples
A ideia era defensável, mas aumentava a superfície de falha desnecessariamente quando comparada a um Google único como escrita.

**Regra:** preferir Google como fonte única de escrita e deixar Outlook/Cora/iCloud como leitura.

### 7. `gws auth setup` ajuda no setup, mas o login embutido pode empurrar scopes demais
O wizard insistiu em presets largos e confundiu a autenticação.

**Regra:** usar o setup para preparar client/project quando útil, mas controlar o login com escopos mínimos e validar saída real.

### 8. PowerShell pode corromper export de credenciais JSON
O `gws auth export --unmasked` no PowerShell adicionou ruído (`Using keyring backend`) e gerou arquivos inválidos/truncados.

**Regra:** validar sempre o início/fim do JSON antes de copiar para o Linux.

### 9. Fonte da verdade única simplifica o sistema inteiro
Escrever em múltiplos provedores complicava roteamento, automação e manutenção.

**Regra:** tudo novo nasce no Tião Calendar; os demais calendários entram como leitura, conflito e contexto.
