# Proveniência numérica

O registo canónico está em [research_log.jsonl](../research_log.jsonl). Os caminhos das entradas anteriores à reorganização são históricos.

O inventário regista caminho anterior, tamanho em bytes e SHA-256. Quando no_arquivo vale 1, proveniencia.zip contém os bytes originais sob a chave SHA-256. Os dados repetidos ocupam uma única entrada. Esta reserva inclui configurações, resultados e código para auditoria. Não é uma segunda instalação nem uma cópia integral de todos os documentos eliminados. Os registos de instalação permanecem aqui para diagnóstico.

Para recuperar um ficheiro individual a partir da raiz do projeto, substituir o caminho antigo pelo desejado. A recuperação cria um ficheiro novo, sem modificar os modelos.
 
```python
import csv
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256

pasta = Path("meta/history")
antigo = "exp/helio/base/E1/inlist"
with (pasta / "inventario.csv").open() as f:
    item = next(r for r in csv.DictReader(f) if r["caminho_anterior"] == antigo)
assert item["no_arquivo"] == "1"
with ZipFile(pasta / "proveniencia.zip") as z:
    dados = z.read(item["sha256"])
assert sha256(dados).hexdigest() == item["sha256"]
with Path("exp/inlist_recuperado").open("xb") as f:
    f.write(dados)
```
