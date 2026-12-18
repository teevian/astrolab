# O interior do Sol visto pelos modos acústicos

O documento principal é main.tex. Usa XeLaTeX ou Tectonic, as fontes STIX incluídas e oito figuras vetoriais. No Overleaf selecionar XeLaTeX. Não é necessário executar o MESA para compilar o texto.

No repositório, a partir da raiz, executar

```bash
python3 exp/scripts/project_log.py render
./meta/report/build.sh
python3 meta/report/package_source.py
```

O PDF é main.pdf. O ficheiro report-source.zip reúne as fontes e um conjunto das tabelas numéricas em dados/. Os caminhos no histórico correspondem ao instante de cada experiência. O registo completo de desenvolvimento permanece no projeto privado.

O programa de desenvolvimento refaz os painéis com `./exp/astrolab figures`. A versão publicada nas fontes usa as figuras e a tabela modos.tex já verificadas. No ZIP, dados/README.md descreve os comandos do projeto completo e as unidades. Os caminhos para as simulações e dados brutos referem-se ao repositório.
