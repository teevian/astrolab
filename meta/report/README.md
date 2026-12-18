# A composição do Sol vista pelos modos acústicos

O documento principal é main.tex. Usa XeLaTeX ou Tectonic, as fontes STIX incluídas e oito figuras vetoriais. No Overleaf selecionar XeLaTeX. Não é necessário executar o MESA para compilar o texto.

No repositório, a partir da raiz, executar

```bash
python3 exp/scripts/project_log.py render
./meta/report/build.sh
python3 meta/report/package_source.py
```

O PDF é main.pdf. O ficheiro report-source.zip reúne as fontes e um conjunto das tabelas numéricas em dados/. Os caminhos no histórico correspondem ao instante de cada experiência. O registo completo de desenvolvimento permanece no projeto privado.

O ZIP contém a tabela pares.tex e a figura atividade.pdf já calculadas. O diretório dados/solar contém os resultados das secções 8 a 10, os parâmetros de cada tentativa e um dicionário das colunas. As instruções de cálculo em dados/solar/README.md pressupõem o repositório de desenvolvimento e as dependências locais. O ZIP permite compilar o artigo sem as simulações brutas.

Em dados/solar/evidencia encontram-se os ficheiros de entrada, os históricos e perfis do MESA e as frequências do GYRE das 14 estruturas da tabela 11. Para conferir as cópias, executar `shasum -a 256 -c evidencia.sha256` em dados/solar.
