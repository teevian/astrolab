"""Package the paper and its evidence without local histories or build products."""
from pathlib import Path
import subprocess
import sys
import zipfile
import csv
import hashlib

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EXP = ROOT / 'exp'
subprocess.run([sys.executable, ROOT/'exp/scripts/project_log.py','render'],cwd=ROOT,check=True)
sources = [*HERE.glob('*.tex'), *HERE.glob('*.ttf'), HERE/'LICENSE_STIX', HERE/'README.md',
           *sorted(p for p in (HERE/'figuras').glob('*.pdf') if p.name!='evolucao.pdf')]
tables = [*sorted((EXP/'study').rglob('*.csv')),
          *(EXP/'observations'/name for name in ('audit.csv','fits.csv','cuts.csv','common.csv','mc.csv'))]
inlists = [p for d in sorted((EXP/'models').iterdir()) if d.is_dir()
           for p in (d/'inlist', d/'history_columns.list',d/'profile_columns.list',d/'gyre.in')]
campaign = EXP/'runs/solar-20261218'
solar = [campaign/f for f in ('f107.csv','bison.csv','kap.sha256','opacity_nodes.csv')]
solar.extend(sorted((campaign/'results').glob('*.csv')))
solar.extend(sorted((campaign/'windows').glob('*.csv')))
assert len(solar)==18
for treatment in ('malha','tempo','opal'):
    for star in ('M1','M2'):
        root=campaign/treatment/star
        chosen=root/'accepted.txt'
        solar.append(chosen)
        for folder in sorted(root.glob('[0-9]')):
            solar.extend([folder/'inlist',folder/'result.json'])
        solar.append(root/chosen.read_text().strip()/'gyre.in')
archive = HERE/'report-source.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
    for p in sources:
        z.write(p,p.relative_to(HERE))
    for p in tables+inlists:
        z.write(p,'dados/'+str(p.relative_to(EXP)))
    for p in solar:
        z.write(p,'dados/solar/'+str(p.relative_to(campaign)))
    baseline=EXP/'runs/verificacao-20261217'
    checks=[]
    with (campaign/'results/models.csv').open() as stream:
        for record in csv.DictReader(stream):
            model,run=record['model'],record['run']
            if run in ('base','tempo_fixed','malha_fixed'):
                folder=baseline/run.split('_')[0]/model
            else:
                folder=campaign/run.split('_')[0]/model/record['iteration']
            for name in ('inlist','gyre.in','LOGS/history.data','solar.profile','freqs_summary.txt'):
                p=folder/name
                dest=f'evidencia/{run}/{model}/{name}'
                z.write(p,'dados/solar/'+dest)
                checks.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+dest)
    assert len(checks)==70
    z.writestr('dados/solar/evidencia.sha256',chr(10).join(checks)+chr(10))
    z.write(EXP/'analysis/solar/README.md','dados/solar/README.md')
    z.write(EXP/'README.md','dados/README.md')
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert len(set(z.namelist()))==len(z.namelist())
    assert len([p for p in z.namelist() if p.startswith('figuras/')])==8
    print(archive,len(z.namelist()),'ficheiros')
