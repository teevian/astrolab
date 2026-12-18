# Heliossismologia solar com quatro modelos

O caderno de 18 de dezembro reúne 34 hipóteses. Abra `caderno/caderno.pdf` e use os marcadores para passar de uma pergunta à seguinte. O índice associa cada página às fontes. As evoluções datam de 17 de dezembro. As hipóteses 32 a 34 usam as estruturas já calculadas.

## Verificar o arquivo sem MESA

Na raiz descompactada, execute os comandos seguintes. O ambiente usado tinha Python 3.9.6, NumPy 2.0.2, SciPy 1.13.1 e Matplotlib 3.9.4. O ficheiro versions.txt da campanha contém as versões de referência.

```bash
shasum -a 256 -c SHA256SUMS
D=exp/runs/verificacao-20261217
H=exp/analysis/hipoteses
python3 "$H/audit_run.py" "$D" --check
python3 "$H/check.py" "$D"
python3 "$H/radial.py" "$D" --check
```

O primeiro teste em Python confronta 12 evoluções e 1140 frequências com a auditoria guardada, incluindo idade, massa, precursor e as alterações dos parâmetros. O segundo verifica por QR a correção de superfície. O último recalcula as quatro tabelas das hipóteses 32 a 34. Os testes usam asserções de Python e devem correr com a otimização desligada.

## Recriar as páginas

Para recompilar o texto paginado basta entrar em caderno e executar Tectonic sobre caderno.tex ou duas passagens de XeLaTeX. A fonte com as fórmulas editáveis é hipoteses.tex. Para voltar a gerar os gráficos e o texto a partir das tabelas, execute na raiz descompactada, usando um destino que ainda não exista.

```bash
D=exp/runs/verificacao-20261217
H=exp/analysis/hipoteses
OUT=replica
python3 "$H/make_book.py" "$D" "$OUT"
python3 "$H/equations.py" "$OUT"
(cd "$OUT" && tectonic caderno.tex)
```

A reprodução do gráfico da hipótese 9 usa a potência de C1–PM2 entre 1,9 e 3,6 mHz guardada em cut4_band.npz. No projeto original esta banda é calculada a partir da série temporal. O texto interpreta os valores desta campanha. Ao substituir as observações ou evoluções, confronte as frases e os arredondamentos com as novas tabelas.

## Ler as medições

Cada pasta de modelo em base, malha e tempo conserva a entrada MESA, o histórico da evolução, a estrutura final, a entrada GYRE, os registos e o catálogo de modos. A pasta spectra reúne as pesquisas auxiliares. Os caminhos de inputs.json são relativos a exp/runs. A auditoria usa também o conjunto anterior identificado por ensaio-20261217.

Em resultados, modelos_base.csv, modelos_malha.csv e modelos_tempo.csv dão o raio e a luminosidade em unidades solares, a velocidade do som em erro RMS percentual, as frequências em µHz e as razões sem dimensão. Os campos vazios identificam grandezas inaplicáveis ou ausentes dos catálogos. Os desdobramentos dos catálogos GYRE são siderais em µHz por unidade de ordem azimutal. Os ajustes ao GOLF indicam a média sinódica em nHz. Só se comparam custos nll na mesma série, com a mesma máscara e a mesma liberdade nas larguras.

Em escala_raio.csv, shift_nHz é a variação da grande separação face à base do mesmo modelo. scaled_shift_nHz repete a diferença depois de multiplicar cada separação pelo raio em unidades solares elevado a 3/2. A coluna outside conta os alvos fora da tolerância original apenas para M1 e M2.

Em padrao_radial.csv, os erros referem-se aos oito intervalos em µHz. centred_bg retira a média aos erros depois da correção. fraction_mean é a contribuição da média para a redução do erro quadrático médio. A unidade de mse_gain é µHz². Em contraste_radial.csv, a diferença é M1 menos M2. low e high são os percentis 2,5 e 97,5 das 300 repetições. Em ensaios_radiais.csv, o mesmo índice reutiliza o mesmo ruído nas duas bandas e nas três resoluções. As 1800 linhas representam 300 realizações distintas. Os dados não incluem a covariância entre dipolos BiSON ou incertezas físicas dos modelos.

## Repetir a campanha no projeto privado

Esta etapa exige o projeto privado completo com as séries temporais GOLF originais, o SDK, MESA r24.08.1 e GYRE 7.2.1. Estes elementos não estão no arquivo. As duas variantes alteram um parâmetro de cada vez e usam uma thread por evolução, enquanto a base usa duas. Não recalibrámos os modelos nos controlos.

```bash
source exp/mesa-env.sh
export OMP_NUM_THREADS=2
H=exp/analysis/hipoteses
R=$(mktemp -d "$PWD/exp/runs/replica.XXXXXX")
./exp/astrolab verify
./exp/astrolab golf | tee "$R/golf.log"
OBS="$(head -n 1 "$R/golf.log")/obs"
python3 "$H/campaign.py" "$R" "$OBS" --run base malha tempo
python3 "$H/observation.py" "$R"
python3 "$H/spectra.py" "$R"
python3 "$H/metrics.py" "$R" base malha tempo
python3 "$H/robustness.py" "$R"
python3 "$H/check.py" "$R"
python3 "$H/rotation.py" "$R" base malha tempo
python3 "$H/shape.py" "$R"
python3 "$H/extended.py" "$R"
python3 "$H/audit_run.py" "$R"
python3 "$H/radial.py" "$R"
python3 "$H/make_book.py" "$R" "$R/livro"
python3 "$H/equations.py" "$R/livro"
python3 exp/scripts/project_log.py render
(cd "$R/livro" && tectonic caderno.tex)
```
