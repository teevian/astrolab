"""Package the paper and its evidence without local histories or build products."""
from pathlib import Path
import subprocess
import sys
import zipfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EXP = ROOT / 'exp'
subprocess.run([sys.executable, ROOT/'exp/scripts/project_log.py','render'],cwd=ROOT,check=True)
sources = [*HERE.glob('*.tex'), *HERE.glob('*.ttf'), HERE/'LICENSE_STIX', HERE/'README.md',
           *sorted((HERE/'figuras').glob('*.pdf'))]
tables = [*sorted((EXP/'study').rglob('*.csv')),
          *(EXP/'observations'/name for name in ('audit.csv','fits.csv','cuts.csv','common.csv','mc.csv'))]
inlists = [p for d in sorted((EXP/'models').iterdir()) if d.is_dir()
           for p in (d/'inlist', d/'history_columns.list',d/'profile_columns.list',d/'gyre.in')]
archive = HERE/'report-source.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
    for p in sources:
        z.write(p,p.relative_to(HERE))
    for p in tables+inlists:
        z.write(p,'dados/'+str(p.relative_to(EXP)))
    z.write(EXP/'README.md','dados/README.md')
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert len(set(z.namelist()))==len(z.namelist())
    assert len([p for p in z.namelist() if p.startswith('figuras/')])==8
    print(archive,len(z.namelist()),'ficheiros')
