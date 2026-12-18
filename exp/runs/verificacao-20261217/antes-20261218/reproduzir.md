# Heliossismologia solar com quatro modelos

O PDF e o índice estão em artigo/. Para recompilar a versão paginada, entrar nessa pasta e executar duas vezes `xelatex caderno.tex` ou uma vez `tectonic caderno.tex`. As equações vetoriais em eq/ foram geradas a partir de hipoteses.tex, que conserva a notação matemática editável. Depois de alterar uma fórmula nessa fonte, gerar novamente as equações numa pasta nova com equations.py.

A pasta execucoes/ contém os ficheiros de entrada, os registos, os perfis e os espectros. Em base/ estão as previsões principais. Em malha/ ou tempo/ varia apenas o parâmetro indicado no respetivo inlist. Em spectra/ estão os cálculos complementares, incluindo as rotações artificiais de M1. Os dados GOLF tratados encontram-se em GOLF/. A configuração inputs.json indica os caminhos na árvore de trabalho original. O manifesto SHA256SUMS refere-se à organização desta cópia e verifica-se com `shasum -a 256 -c SHA256SUMS`.

# Reprodução no projeto privado

A reprodução integral pressupõe a árvore de Astrolab com as séries originais, controlos, modelos, precursor e dados bibliográficos. O arquivo não distribui o MESA, o SDK ou as séries temporais originais. O código incluído documenta a versão usada. Não se devem sobrepor execuções. Os caminhos seguintes são relativos à raiz do projeto e exigem uma pasta nova. Definir OBS com o caminho que o lançador golf imprime, seguido de /obs.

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
python3 "$H/make_book.py" "$R" "$R/livro"
python3 "$H/equations.py" "$R/livro"
python3 exp/scripts/project_log.py render
(cd "$R/livro" && tectonic caderno.tex)
```

O gerador conserva interpretações e valores arredondados específicos desta reprodução. Antes de usar o texto com outro conjunto de cálculos, confrontar as frases com as tabelas. A auditoria usa também o conjunto arquivado ensaio-20261217 para testar reprodutibilidade.

# Leitura das tabelas

modelos_base.csv reúne os diagnósticos. Dnu é a média dos oito intervalos radiais em µHz. rms_c é o RMS relativo da velocidade do som em percentagem. As razões são adimensionais. As frequências acústicas e as correções de superfície estão em µHz. Nos catálogos GYRE, dfreq_rot está em µHz siderais por unidade de ordem azimutal. Os desdobramentos dos ajustes ao GOLF estão em nHz sinódicos quando a coluna termina em nHz. Menor nll significa melhor ajuste na mesma série, máscara e modelo de larguras. Os modelos sem rotação têm campos vazios para as quantidades que não lhes são aplicáveis. As simulações com diferentes perfis mas o mesmo índice partilham a realização de ruído.
