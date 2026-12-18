"""Generate the paired table, never impute a missing run."""
import sys,csv
from pathlib import Path
src,dst=map(Path,sys.argv[1:3])
with (src/'models.csv').open() as stream:rows=list(csv.DictReader(stream))
names={'base':'OP de referência','malha_fixed':'Malha, fixo','malha':'Malha, recalibrado',
       'tempo_fixed':'Passo, fixo','tempo':'Passo, recalibrado','opal_fixed':'OPAL, fixo','opal':'OPAL, recalibrado'}
if '--pilot' not in sys.argv:assert len(rows)==14
def fmt(x,n):return f'{float(x):.{n}f}'.replace('.',',')
with dst.open('x') as out:
    for name,label in names.items():
        group=sorted([r for r in rows if r['run']==name],key=lambda x:x['model'])
        if not group:continue
        assert [r['model'] for r in group]==['M1','M2']
        if name.endswith('_fixed'):print(r'\midrule',file=out)
        values=[label]+[fmt(1e4*float(i['max_log']),2) for i in group]
        for field in ['sound_pct','r02','raw27','bg27']:
            values.extend(fmt(float(i[field])*(1000 if field=='r02' else 1),3) for i in group)
        print(' & '.join(values)+r'\\',file=out)
