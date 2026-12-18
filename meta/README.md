# Astrolab · A composição do Sol vista pelos modos acústicos

**[Artigo em PDF](report/main.pdf)** · [Fonte LaTeX](report/main.tex) · [Pacote para compilação](report/report-source.zip) · [Resultados dos quatro modelos](../exp/study/models.csv) · [Reprodução](../exp/README.md)

A questão do estudo é saber que características do interior solar se conseguem distinguir com os picos observados pelo GOLF. A primeira comparação testa a composição. A segunda usa as componentes desses mesmos picos para testar o transporte de momento angular.

## Modelos do artigo

| ID | Nome no histórico | Física | Comparação válida |
|---|---|---|---|
| [M1](../exp/models/M1/inlist) | E1 | GS98, difusão, Eddington | Referência escolhida pelo perfil do som |
| [M2](../exp/models/M2/inlist) | A3 | AGSS09 fotossférica, difusão, Eddington | M1–M2 com opacidades e calibração próprias |
| [M3](../exp/models/M3/inlist) | R | GS98, difusão, rotação e vento | Referência dinâmica |
| [M4](../exp/models/M4/inlist) | M | Mesmos parâmetros de M3 e transporte interno Spruit–Tayler | M3–M4 a vento e precursor fixos |

Todas as estruturas têm uma massa solar e 4,57 mil milhões de anos. M3 e M4 usam outro ponto de calibração e outra resolução. Subtrair M1 a M3 confundiria a rotação com estas diferenças. Os nomes E1, A3, R e M só têm valor de proveniência nas entradas preservadas.

## Percurso e evidência

| Secções | Pergunta | Resultado e suporte |
|---|---|---|
| 1–3 | Qual mistura escolher sem ajustar o GOLF? | [M1 reproduz melhor o som](../exp/study/acoustic/sound.csv). RMS relativo de 0,251% contra 0,528%. Ambas as bases convectivas são demasiado superficiais. |
| 4–5 | Que frequências se observam? | [36 centros ajustados](../exp/observations/catalog.csv). Em C1–PM2, com máscara, a média radial é 134,305 ± 0,015 µHz. A dispersão é condicional ao ajuste. |
| 6 | Basta acertar na média? | [Controlo circular](../exp/study/circular.csv). Um desvio de 0,009 µHz coexiste com erros de 12,595 µHz RMS nos nove centros. |
| 7–8 | Por que M2 se aproxima mais dos centros brutos? | [Diagnósticos comuns](../exp/study/diagnostics_bands.csv). Nos 27 modos reservados, o RMS passa de 2,735 para 0,212 µHz em M1 e de 2,066 para 0,662 em M2 após correção treinada em dipolos BiSON. A correção também pode absorver erros interiores. |
| 9 | Qual é a sensibilidade à lei de superfície e à atividade? | [Três leis](../exp/runs/solar-20261218/results/fits.csv) e [referências de atividade](../exp/runs/solar-20261218/results/epochs.csv). A lei de dois termos apresenta o menor erro nos dipolos omitidos e nos 27 centros reservados. |
| 10 | O que muda com a resolução e a opacidade? | [14 estruturas](../exp/runs/solar-20261218/results/models.csv). Com OPAL recalibrado, os RMS de M1 e M2 nos centros corrigidos são 0,259 e 0,640 µHz. [Reprodução e unidades](../exp/analysis/solar/README.md). |
| 11 | Que transporte descreve os multipletos? | [16 variantes do ajuste](../exp/study/rotation.csv). M4 é preferido a M3. O controlo constante de 397 nHz ajusta ainda melhor. O teste não identifica um dínamo. |
| 12 | Que conclusão resiste aos controlos? | A velocidade do som, as razões e as frequências corrigidas favorecem M1 nos quatro pares calibrados. A base da zona convectiva continua demasiado próxima da superfície. |

## O que falta demonstrar

Um refinamento por dimensão testa a estabilidade da ordenação. Estimar a ordem de convergência exigiria mais resoluções. As duas janelas de 1996 têm atividade semelhante. Para distinguir efeitos do ciclo e dos instrumentos precisamos de épocas simultâneas com diferentes níveis de atividade. Nos ensaios de transporte, o teste contra desdobramento nulo deixa em aberto a identificação do mecanismo físico.

## Dados e rastreabilidade

- [Guião de Capelo](student_project-package_26-27/Astrophysics_Laboratory_Project_Guide_2026-2027.pdf), [dados originais](student_project-package_26-27) e [documentação da série GOLF](student_project-package_26-27/DataSeries/readme_data_golf.txt). O pacote é de 2026–27. A primeira página do guião conserva 2025–26.
- [Aerts, Christensen-Dalsgaard e Kurtz](Asteroseismology_Aerts%20et%20al..pdf), §§3.4 e 3.8. [Bibliografia solar](baseres/sun/README.md) e [dados de referência](baseres/sun/dados/README.md).
- [Histórico completo](RESEARCH_LOG.md) gerado a partir de [research_log.jsonl](research_log.jsonl). O [inventário de migração](history/inventario.csv) conserva os caminhos antigos e os hashes. Os ensaios históricos não são instruções de execução.
- Os antigos modelos em helio/base e labastro/experiments foram reunidos em [models](../exp/models). Os testes auxiliares estão em [controls](../exp/controls). Em labastro, N era o controlo sem difusão. No ensaio de rotação do núcleo, N designava Newton com difusão. As duas séries estão agora distinguidas.
- As pastas ocultas .local e .venv alojam as dependências existentes. Os atalhos do projeto dependem delas.
