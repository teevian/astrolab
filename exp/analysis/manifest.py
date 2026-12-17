"""Run once when designating a new frozen reference, from the project root."""
from pathlib import Path
from hashlib import sha256
root=Path(__file__).resolve().parents[2]
inputs=[root/'exp'/d for d in ('models','controls','engine','observations','study')]
paths=[p for d in inputs for p in d.rglob('*') if p.is_file() and not p.name.startswith('.') and p.name!='SHA256SUMS']
base=root/'meta/student_project-package_26-27'
paths+=list((base/'DataSeries').glob('*.dat'))+[base/'SoundSpeed/basu_09.txt']
paths+=[root/'meta/baseres/sun/dados'/n for n in ('BiSON_Broomhall2009_quiet.txt','GOLF_Lazrek1997.csv')]
with (root/'exp/study/SHA256SUMS').open('x') as out:
    for p in sorted(paths):print(sha256(p.read_bytes()).hexdigest(),p.relative_to(root),sep='  ',file=out)
