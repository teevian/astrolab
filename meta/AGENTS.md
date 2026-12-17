# Astrolab

## Separação entre desenvolvimento e entrega

- `exp/` é o único espaço de desenvolvimento científico dos agentes (código,
  modelos, experiências e resultados). Trabalhar aí por omissão.
- `meta/` contém o plano, a bibliografia, os dados originais, o histórico e o
  artigo. Consultar e manter estes documentos quando a tarefa o exigir.
- `sism/` é a versão de entrega e publicação, mantida manualmente pelo Telmo.
  Não consultar, editar, copiar, sincronizar, testar ou escrever em `sism/`
  sem pedido explícito do utilizador que identifique essa pasta. Nas restantes
  tarefas, tratar `sism/` como inexistente. Nunca propagar alterações de
  `exp/` para `sism/` automaticamente.
- Ao concluir uma tarefa experimental, indicar os ficheiros e as alterações
  relevantes para que o Telmo as possa reproduzir manualmente na versão de
  entrega, quando o decidir.
- Conservar a separação Git: apenas `sism/` é elegível para a publicação;
  não adicionar, publicar ou fazer commit das pastas privadas.

## Registo obrigatório de desenvolvimento

- Antes de trabalhar, consultar `meta/RESEARCH_LOG.md` e os ficheiros relevantes.
- Registar cada alteração material de código, configuração, métodos, bibliografia,
  análise ou texto com `exp/scripts/project_log.py`. As funções Python podem chamar
  `record_activity` diretamente. O registo canónico é `meta/research_log.jsonl`;
  `meta/RESEARCH_LOG.md` e `meta/report/generated/research_log.tex` são vistas geradas.
- Incluir motivo, método/parâmetros, ficheiros de entrada/saída, resultado,
  limitações e uma nota que explique o impacto no artigo. Identificar propostas,
  falhas e resultados negativos; não transformar uma proposta em trabalho concluído.
- Registar entradas e saídas com hashes quando os ficheiros existirem. Preservar
  as configurações e os resultados anteriores antes de uma nova execução.
- Não apagar nem reescrever entradas antigas. Corrigir uma entrada acrescentando
  outra que identifique a anterior. Não inventar datas ou pormenores de trabalhos
  anteriores: entradas reconstituídas devem ser marcadas como retrospetivas.
- As execuções MESA/GYRE pelo lançador, a regeneração dos diagnósticos do relatório
  e alterações à bibliografia citada já têm registo automático. Acrescentar uma
  entrada manual para a interpretação científica e para alterações fora desses
  comandos. Leituras, verificações sem alterações e empacotamento idêntico não
  precisam de entradas repetidas.
- Em cada revisão do artigo, integrar métodos, escolhas e análises nas secções
  científicas correspondentes. O apêndice de histórico é uma pista de auditoria,
  não substitui essa integração. Na raiz, executar `python3 exp/scripts/project_log.py render`
  antes de compilar ou distribuir o relatório.
- Manter o artigo em duas colunas, com título e resumo a toda a largura. Usar
  `figure*`/`table*` para elementos largos e dividir equações extensas.
- Manter um estilo lógico, dedutivo, natural e denso. Distinguir resultados próprios,
  resultados publicados e análises por executar. Não atribuir credenciais ao autor.

## Verificação e entrega

- Não declarar compilação ou validação visual do PDF sem sucesso efetivo do motor
  LaTeX. Na sua ausência, verificar fontes e indicar essa limitação.
- Depois de alterações ao relatório, atualizar `meta/report/report-source.zip` com
  `python3 meta/report/package_source.py`. Não incluir caches ou ficheiros auxiliares.
