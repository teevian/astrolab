# Astrolab · reprodução do estudo

A referência científica é [models.csv](study/models.csv). A interpretação está no [artigo](../meta/report/main.pdf). Para começar, executar na raiz do repositório, com o ambiente local já instalado.

```bash
./exp/astrolab status
./exp/astrolab verify
```

O lançador carrega o ambiente, fixa duas threads e cria uma pasta isolada por repetição em runs. A verificação rápida usa uma pasta temporária. Um resultado novo só passa a referência após revisão. Não se escolhe automaticamente a pasta mais recente.

## Comandos

| Comando a partir da raiz | Operação |
|---|---|
| `./exp/astrolab verify` | Verifica o manifesto, idade e massa, precursor comum, pesquisa GYRE, ajuste C1–PM2, perfil de Basu, razões, correção, desdobramentos e teste do núcleo. |
| `./exp/astrolab analyse` | Recalcula os diagnósticos a partir dos modelos guardados. Volta a ajustar as quatro séries com duas máscaras e os perfis de rotação com duas escolhas de largura. |
| `./exp/astrolab golf` | Refaz o catálogo e 300 simulações por hipótese a partir dos dados originais. A semente é 20261211. |
| `./exp/astrolab figures` | Gera oito figuras vetoriais e modos.tex em pasta nova. |
| `./exp/astrolab gyre` | Repete o GYRE nos quatro solar.mesa e compara os catálogos. Aceita uma seleção como `./exp/astrolab gyre M3 M4`. |
| `./exp/astrolab check-build` | Compila os dois conjuntos Fortran em diretórios temporários da execução. |
| `./exp/astrolab mesa M1 M2` | Evolui as estruturas com os parâmetros finais e repete o GYRE. |
| `./exp/astrolab mesa M3 M4` | Retoma as evoluções no mesmo initial.mod e usa o torque do vento definido em engine/rotation. |
| `./exp/astrolab calibrate M1 M2` | Repete a calibração estrutural por Broyden, até quatro evoluções por composição. Não recebe frequências observadas. |

MESA r24.08.1, GYRE 7.2.1, Python 3.9, NumPy 2.0.2, SciPy 1.13.1 e Matplotlib 3.9.4 foram usados nas execuções de referência. Outros ambientes podem alterar os arredondamentos. As comparações byte a byte em analyse e golf são testes de regressão na instalação local. Para trabalho interativo usar `source exp/mesa-env.sh`.

## Entradas, modelos e resultados

| Caminho | Conteúdo |
|---|---|
| [models](models) | M1 e M2 para composição. M3 e M4 para transporte. Cada pasta contém inlist completo, listas de colunas, histórico, estrutura, perfil, ficheiro GYRE, frequências e registos. |
| [engine](engine) | Fontes Fortran e makefiles. O estado [precursor](engine/precursor) termina em L nuclear / L ≥ 0,99. O binário de rotação usa a rotina de torque. A matriz inicial de Broyden vem da grelha GS98. |
| [observations](observations) | Séries tratadas, parâmetros, janelas, catálogo e recuperações. A série principal é cut4, de C1–PM2. Os identificadores de canal 0 a 3 correspondem a C1–PM1, C1–PM2, C2–PM1 e C2–PM2. |
| [analysis](analysis) | Código das medições e da comparação. O ponto de entrada é study.py. |
| [study](study) | Tabelas de referência do artigo. O manifesto SHA256SUMS fixa entradas e saídas. |
| [controls](controls) | N e D isolam difusão com recalibração. H1 e T2 testam atmosferas. M1_fine e D_fine testam resolução. circular é ajustado à média GOLF. scan varia a pesquisa GYRE. core conserva os espectros teóricos de rotação uniforme e central aumentada. |
| [scripts](scripts) | Instalação e registo obrigatório. |

## Como ler as tabelas

- [models.csv](study/models.csv) usa L e R solares, abundâncias em fração de massa, base convectiva em r/R, desvio do som em percentagem e frequências em µHz. As colunas rotacionais estão vazias nos modelos sem rotação.
- [seismic.csv](study/seismic.csv) usa 36 centros, nove radiais n=15–23 e oito razões r02 em 16–23. [diagnostics_bands.csv](study/diagnostics_bands.csv) usa sete ordens comuns 16–22 para r02, r01 e r10, nove pares para cada pequena separação e 27 modos reservados para a correção de superfície. BG27 e BG27_short usam, respetivamente, as ordens 12–25 e 14–23 dos dipolos BiSON.
- [acoustic](study/acoustic) separa frequências radiais, intervalos e perfis. Em profile.csv o resíduo é (observação − modelo)/modelo. Nos centros é modelo − GOLF, em µHz.
- [rotation.csv](study/rotation.csv) conserva o custo nll para cada hipótese. Comparar apenas linhas com o mesmo canal, máscara e tratamento de larguras. As médias são sinódicas e por unidade de m. Em [transport](study/transport) as médias por grau das ordens 8–15 são siderais. A conversão orbital é de aproximadamente 31,7 nHz.
- Os nomes originais E1, A3, R e M aparecem apenas como proveniência dos modelos M1, M2, M3 e M4. As iterações de [calibração](study/calibration_trace.log) e as variações locais em [local.csv](study/local.csv) documentam a escolha dos parâmetros.
