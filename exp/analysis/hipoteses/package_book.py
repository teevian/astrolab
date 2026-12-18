"""Private archive of a completed campaign. Keep project-relative paths for Python replay."""
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import zipfile

here = Path(__file__).resolve().parent
exp = here.parents[1]
project = exp.parent
root = Path(sys.argv[1]).resolve()
book = root / sys.argv[2]
out = root / (sys.argv[3] + '.zip')
assert root.parent == exp/'runs'
subprocess.run([sys.executable, exp/'scripts/project_log.py', 'render'], check=True, cwd=project)
with (book/'indice.csv').open() as stream:
    pages = [int(row['page']) for row in csv.DictReader(stream)]
assert pages == list(range(1, len(pages)+1))
assert {p.name for p in (book/'figuras').glob('*.pdf')} == {f'h{i:02}.pdf' for i in pages}
assert (book/'caderno.pdf').stat().st_size > 0
paths = {}


def add(p, name=None):
    if name is None:
        name = p.relative_to(project).as_posix()
    assert name not in paths and p.is_file(), p
    paths[name] = p


for p in book.rglob('*'):
    if p.is_file() and (p.suffix in ('.ttf', '.pdf', '.csv', '.tex') or p.name == 'LICENSE_STIX'):
        add(p, 'caderno/' + p.relative_to(book).as_posix())
add(root/'reproduzir.md', 'reproduzir.md')
for name in ['inputs.json', 'versions.txt', 'check.log', 'audit.log', 'verify39.log']:
    add(root/name)
for p in (root/'resultados').glob('*.csv'):
    add(p)
inputs = {'inlist', 'initial.mod', 'history_columns.list', 'profile_columns.list', 'gyre.in'}
outputs = {'solar.mod', 'solar.mesa', 'solar.profile', 'history.data', 'run.log', 'gyre.log', 'freqs_summary.txt'}
for folder in ['base', 'malha', 'tempo', 'spectra']:
    for path in (root/folder).rglob('*'):
        if path.is_file() and path.name in (inputs | outputs):
            add(path)
obs = root.parent/json.loads((root/'inputs.json').read_text())['GOLF']
for p in obs.iterdir():
    if p.suffix in ('.csv', '.npz', '.npy'):
        add(p)
if (book/'cut4_band.npz').exists() and not (obs/'cut4_band.npz').exists():
    add(book/'cut4_band.npz', (obs/'cut4_band.npz').relative_to(project).as_posix())
# Independent inputs required by audit_run.py --check.
ref = root.parent/'ensaio-20261217/inputs.json'
add(ref)
old = json.loads(ref.read_text())
for name in ('catalog.csv', 'mc.csv', 'mc_centres.npy'):
    add(root.parent/old['GOLF']/name)
for k in ('M1','M2','M3','M4'):
    add(root.parent/old[k]/'freqs_summary.txt')
    add(root.parent/old[k]/'gyre.log')
    for p in (exp/'models'/k).iterdir():
        if p.name in inputs or p.name == 'freqs_summary.txt':
            add(p)
for p in [*here.glob('*.py'), *exp.glob('analysis/*.py'), exp/'scripts/project_log.py',
          exp/'astrolab', exp/'mesa-env.sh', exp/'engine/precursor/solar.mod', exp/'engine/D_jacobian.json',
          *exp.glob('engine/*/src/*.f90'), *exp.glob('engine/*/make/makefile'),
          exp/'controls/core/pNrigid/gyre.in', exp/'controls/core/gNrigid/gyre.in',
          exp/'study/transport/howe_splitting.csv',
          project/'meta/student_project-package_26-27/SoundSpeed/basu_09.txt']:
    add(p)
for name in ['GOLF_Lazrek1997.csv','BiSON_Broomhall2009_quiet.txt','B16_estrutura.csv']:
    add(project/'meta/baseres/sun/dados'/name)
with zipfile.ZipFile(out, 'x', zipfile.ZIP_DEFLATED, compresslevel=5) as z:
    sums = []
    for name,p in sorted(paths.items()):
        blob = p.read_bytes()
        z.writestr(name, blob)
        sums.append(hashlib.sha256(blob).hexdigest()+'  '+name)
    z.writestr('SHA256SUMS', '\n'.join(sums)+'\n')
with zipfile.ZipFile(out) as z:
    assert z.testzip() is None
    assert len(z.namelist()) == len(paths)+1
    for row in z.read('SHA256SUMS').decode().splitlines():
        digest,name = row.split('  ',1)
        assert hashlib.sha256(z.read(name)).hexdigest() == digest
    print(out, len(paths), 'verified files')
