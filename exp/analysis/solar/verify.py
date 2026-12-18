"""Recompute all wide-band quiet transfer errors by direct least squares, including leave-one-out."""
from pathlib import Path
import numpy as np
import csv,sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'hipoteses'))
import metrics as m
D=Path(sys.argv[2])
def read(name):return list(csv.DictReader((D/'results'/name).open()))
fits=read('fits.csv')
stars=read('models.csv')
assert len(stars)==14 and len(fits)==504
assert len(read('profiles.csv'))==len(m.basu)*14
reference=set(m.modes(m.source('M1')))
assert len(reference)==74
for a in stars:
    k,kind=a['model'],a['run']
    if kind=='base':p=m.source(k)
    elif kind in ('malha_fixed','tempo_fixed'):p=m.source(k,kind[:-6])
    else:
        folder=D/kind.split('_')[0]/k
        p=folder/a['iteration']
        if not kind.endswith('fixed'):
            assert json.loads((p/'result.json').read_text())['accepted'] and a['iteration']==(folder/'accepted.txt').read_text()
    h=m.table(p/'LOGS/history.data')
    assert max(np.diff(h['star_age']))<float(a['cap_myr'])*1e6*1.00001
    modes=m.modes(p)
    # At fixed parameters M1 OPAL gains one low radial at the 1550 microHz scan boundary.
    extra={(10,0)} if (k,kind)==('M1','opal_fixed') else set()
    assert set(modes)==reference|extra and set(m.keys)<=reference
    assert all(1550<=v['Refreq']<=4100 for v in modes.values())
    for r in fits:
        if (r['model'],r['run'],r['epoch'])!=(k,kind,'quiet'):continue
        def row(i):
            mode=modes[i];x=mode['Refreq']/3000;I=mode['E_norm']
            return dict(BG2=[x**(-1)/I,x**3/I],BG3=[x**3/I],K49=[x**4.9])[r['law']]
        t=[(n,1) for n in (range(12,26) if r['band']=='wide' else range(14,24))]
        u=[i for i in m.keys if i[1]!=1]
        def coeff(t):
            return np.linalg.lstsq([row(i) for i in t],[m.bi[i][0]-modes[i]['Refreq'] for i in t],rcond=None)[0]
        loo=[modes[i]['Refreq']+np.dot(row(i),coeff([j for j in t if i!=j]))-m.bi[i][0] for i in t]
        c=coeff(t)
        errors=[modes[i]['Refreq']+np.dot(row(i),c)-m.data[i] for i in u]
        np.testing.assert_allclose([m.rms(loo),m.rms(errors),(errors[-3]-errors[0])/8],
                            [float(r[f]) for f in ('loo14_or_10','rms27','bias')],atol=1.e-9,rtol=0.)
print('14 models, 74 common modes and one extra radial in uncalibrated M1 OPAL. Checked all 84 quiet fits and 1008 omitted-mode predictions to 1e-9 microHz.')
