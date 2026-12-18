# Composição, opacidade e frequências solares

Os resultados de 18 de dezembro estão em exp/runs/solar-20261218. As pastas malha, tempo e opal contêm as tentativas numeradas de cada modelo. accepted.txt indica a evolução aceite. O primeiro cálculo OPAL conserva os parâmetros da referência OP. Os ensaios a resolução superior com parâmetros fixos estão em exp/runs/verificacao-20261217. Os valores nos ficheiros de saída são calculados a partir de history.data, solar.profile e freqs_summary.txt. O catálogo GOLF foi ajustado na campanha golf-t2yv3pt9.

A partir da raiz do projeto, para recalcular os diagnósticos sem voltar a executar o MESA, escolher um destino novo para cada comando que cria uma pasta ou ficheiro. A extração do catálogo exige pypdf. O catálogo bison.csv e os 183 fluxos diários f107.csv já estão guardados.

~~~bash
source exp/mesa-env.sh
export OMP_NUM_THREADS=1
H=exp/analysis/solar
B=exp/runs/verificacao-20261217
D=exp/runs/solar-20261218
T=$(mktemp -d "$D/review-XXXXXXXX")
python3 "$H/analyse.py" "$B" "$D" "$T/results"
python3 "$H/contrast.py" "$B" "$T/results"
python3 "$H/windows.py" "$B" "$D" "$T/windows"
python3 "$H/opacity.py" "$B" "$T"
python3 "$H/table.py" "$T/results" "$T/pares.tex"
python3 "$H/figure.py" "$D" "$T/results" "$T/atividade.pdf"
~~~

Para repetir a calibração, criar outra pasta em exp/runs e usar o comando seguinte. Requer o executável star já compilado da campanha de referência, os dados MESA e o GYRE configurados no ambiente. Há até seis execuções em paralelo, com uma thread cada. As tentativas escrevem no registo do projeto.

~~~bash
U=$(mktemp -d "exp/runs/recal-XXXXXXXX")
cp "$D/f107.csv" "$D/bison.csv" "$U/"
python3 "$H/calibrate.py" "$U"
~~~

## Dicionário das tabelas

| Ficheiro | Conteúdo |
|---|---|
| models.csv | Uma evolução por linha. Parâmetros iniciais, resolução, luminosidade e raio em unidades solares, abundâncias e testes sísmicos. max_log é a maior das três diferenças logarítmicas em módulo. Os nomes com sufixo _fixed identificam os ensaios sem reajuste. |
| changes.csv, profiles.csv | Diferenças relativas ao caso indicado em relative_to e velocidade do som nos raios da inversão. O erro do som está em percentagem. |
| fits.csv, modes.csv | BG2 combina os termos inverso e cúbico, BG3 usa apenas o cúbico, K49 ajusta a amplitude de uma potência com expoente 4,9. wide usa as ordens 12 a 25 e short as ordens 14 a 23. A coluna loo14_or_10 é o erro RMS ao omitir um dipolo de cada vez. modes.csv contém os resíduos nos 27 modos reservados para a banda larga em Sol calmo. |
| spread.csv, contrasts.csv | Amplitude entre prescrições e diferença entre erros de M2 e M1. São sensibilidades a escolhas, sem pesos probabilísticos. |
| paired_mc.csv | Diferença de RMS, M2 menos M1, em 300 realizações comuns dos centros GOLF e do catálogo BiSON de Sol calmo. Preservam-se as covariâncias simuladas do GOLF e assume-se independência dos erros publicados dos dipolos e dos instrumentos. |
| epochs.csv, shifts.csv, epoch_ratios.csv | Comparação direta de 36 centros, alterações por modo e razões de separações. raw é o ajuste BiSON original, quiet e mid são as listas corrigidas para 64 e 118 sfu. 1996 interpola para o fluxo ajustado dos dias úteis, observed para o fluxo à distância da Terra e full para o ajustado dos 183 dias. |
| windows.csv, window_modes.csv, window_differences.csv | Ajustes em janelas disjuntas de 91 dias. mask é o início de um corte de quatro dias. A diferença subtrai o primeiro período ao segundo. As quatro séries partilham a realização solar. |
| opacity_nodes.csv, kap.sha256 | Comparações nos nós comuns OP e OPAL mais próximos dos valores de log T e log R dos perfis de referência e hashes das tabelas MESA. log R é log da densidade menos três vezes log T mais dezoito em cgs. X e Z são fixados nos nós indicados. |

Todas as frequências e separações estão em microhertz. Os rácios são adimensionais. As diferenças de frequência usam modelo menos GOLF ou catálogo menos GOLF. A separação radial usa n de 15 a 23. Os 27 centros reservados são de graus 0, 2 e 3.

O fluxo diário às 20 UTC vem do [arquivo canadiano](https://www.spaceweather.gc.ca/solar_flux_data/daily_flux_values/F107_1996_2007.txt). A tabela reproduz os valores observados e ajustados a 1 UA, em sfu. As frequências BiSON e os seus desvios vêm das tabelas 1 a 3 de [Broomhall et al. (2009)](https://doi.org/10.1111/j.1745-3933.2009.00672.x). extract.py recebe como argumento uma pasta de saída e verifica a lista de Sol calmo contra o catálogo original do projeto. As frequências interpoladas não representam espectros simultâneos.

## Retoma de M1 com OPAL

A tentativa 3 interrompida durante a preparação do modelo ficou em previous/interrupted-M1-opal-3. A pasta recovery contém a repetição completa com o mesmo inlist. O script calibrate.py recebe a nova pasta, a opção --resume, o tratamento, o modelo e a pasta que contém os passos anteriores. Verifica os resíduos a partir dos históricos e reconstrói as atualizações antes de retomar. O diretório opal/M1/3 guarda uma cópia da evolução aceite, que pode ser conferida com os hashes no ZIP. Para verificar os 84 ajustes de Sol calmo e os 1008 testes de omissão executar `python3 "$H/verify.py" "$B" "$D"` com as variáveis definidas acima.
