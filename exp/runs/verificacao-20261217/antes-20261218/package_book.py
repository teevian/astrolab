"""Bundle compiled pages, rebuildable TeX, numerical evidence and a checksum manifest."""
from pathlib import Path
import hashlib, sys, json, zipfile, subprocess, csv
here=Path(__file__).resolve().parent
exp=here.parents[1]
root=Path(sys.argv[1]).resolve()
book=root/sys.argv[2]
obs=root.parent/json.loads((root/'inputs.json').read_text())['GOLF']
out=root/(sys.argv[3]+'.zip')
subprocess.run([sys.executable,exp/'scripts/project_log.py','render'],check=True,cwd=exp.parent)
assert len(list(csv.DictReader((book/'indice.csv').open())))==len(list((book/'figuras').glob('*.pdf')))
paths={}
def add(p,name):
    assert name not in paths and p.is_file()
    paths[name]=p
for p in book.rglob('*'):
    if p.is_file() and (p.suffix in ['.ttf','.pdf','.csv','.tex'] or p.name=='LICENSE_STIX'):
        add(p,'artigo/'+p.relative_to(book).as_posix())
for p in (root/'resultados').glob('*.csv'):add(p,'resultados/'+p.name)
for folder in ['base','malha','tempo','spectra']:
    for path in (root/folder).rglob('*'):
        if path.is_file() and path.name in ['inlist','initial.mod','history_columns.list','profile_columns.list','solar.mesa','solar.profile','history.data','gyre.in','run.log','gyre.log','freqs_summary.txt']:
            add(path,'execucoes/'+path.relative_to(root).as_posix())
for p in obs.iterdir():
    if p.suffix in ('.csv','.npz','.npy'):add(p,'GOLF/'+p.name)
for p in [*here.glob('*.py'),*exp.glob('analysis/*.py'),exp/'scripts/project_log.py',exp/'astrolab',exp/'mesa-env.sh',
          *exp.glob('engine/*/src/*.f90'),*exp.glob('engine/*/make/makefile')]:
    add(p,'codigo/'+p.relative_to(exp.parent).as_posix())
for p in [root/'inputs.json',root/'versions.txt',root/'check.log',root/'verify39.log',root/'reproduzir.md']:
    add(p,p.name)
for p in [exp/'study/transport/howe_splitting.csv',exp.parent/'meta/student_project-package_26-27/SoundSpeed/basu_09.txt',exp.parent/'meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt']:
    add(p,'referencias/'+p.name)
with zipfile.ZipFile(out,'x',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
    sums=[]
    for name,p in sorted(paths.items()):
        blob=p.read_bytes()
        z.writestr(name,blob)
        sums.append(hashlib.sha256(blob).hexdigest()+'  '+name)
    z.writestr('SHA256SUMS','\n'.join(sums)+'\n')
with zipfile.ZipFile(out) as z:
    assert z.testzip() is None
    for row in z.read('SHA256SUMS').decode().splitlines():
        digest,name=row.split('  ',1)
        assert hashlib.sha256(z.read(name)).hexdigest()==digest
    print(out,len(paths),'verified files')
