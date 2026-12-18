"""Cross-check activity-dependent ratios and construct paired contrasts for the paper."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'hipoteses'))
import metrics as m
D=Path(sys.argv[2])
def by(name):return m.read(D/(name+'.csv'))
def write(name,data):
    import csv
    with (D/(name+'.csv')).open('x') as out:
        w=csv.DictWriter(out,fieldnames=data[0]);w.writeheader();w.writerows(data)
shifts=by('shifts')
def ratios(epoch):
    q={(r['n'],r['l']):r['bison'] for r in shifts if r['epoch']==epoch}
    return m.diagnostics(q,range(16,23))
tab=[]
for e in ['quiet','1996','observed','full','mid','raw']:
    q=ratios(e)
    r=q[:,4]-ratios('quiet')[:,4]
    row=dict(epoch=e,r02_change=m.rms(r),mean_change=r.mean())
    for k in ['M1','M2']:
        model=m.ratios(m.modes(m.source(k)))[0]
        row[k]=m.rms(model(q[:,0])-q[:,4])
    tab.append(row)
write('epoch_ratios',tab)
fits=by('fits')
rows=[]
for r in fits:
    if r['model']!='M1':continue
    filters=['run','epoch','band','law']
    s,=fits[(fits['model']=='M2')&np.logical_and.reduce([fits[f]==r[f] for f in filters])]
    rows.append(dict(**{f:r[f] for f in filters},rms_diff=s['rms27']-r['rms27'],bias_diff=abs(s['bias'])-abs(r['bias'])))
write('contrasts',rows)
models=by('models')
def select(k,kind):
    x,=models[(models['model']==k)&(models['run']==kind)]
    return x
changes=[]
for r in models:
    k,kind=r['model'],r['run']
    if kind=='base':continue
    initial=select(k,'base')
    if kind.endswith('_fixed'):
        for name in ['alpha','Y0','Z0']:assert initial[name]==r[name]
    for ref in (['base'] if kind.endswith('_fixed') else ['base',kind+'_fixed']):
        old=select(k,ref)
        changes.append(dict(model=k,run=kind,relative_to=ref,**{f:r[f]-old[f] for f in
            ['Y0','Z0','alpha','max_log','Ys','rcz','sound_pct','r02','Dnu','raw27','bg27']}))
write('changes',changes)
for kind in dict.fromkeys(models['run']):
    a=select('M1',kind);b=select('M2',kind)
    contrast=[r['rms_diff'] for r in rows if r['run']==kind]
    print(kind,'d(sound, raw, BG2)',*[round(b[z]-a[z],5) for z in ['sound_pct','raw27','bg27']], 'range',min(contrast),max(contrast))
