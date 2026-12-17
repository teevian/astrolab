"""Rotation templates matched at the same non-radial mean before adding a common noise field."""
from rotation import *
templates={k:fields(modes(source(k)),'dfreq_rot') for k in K[2:]}
# Observed common splitting is an empirical reference, never a physical MESA calibration.
target=x[-1]+orbit
matched={k:t*target/t[nonrad].mean() for k,t in templates.items()}
matched['uniform']=np.full((g.K,2),target)
for t in matched.values(): np.testing.assert_allclose(t[nonrad].mean(),target)
def trial(i):
    rng=np.random.default_rng(2026121800+i)
    noise=(rng.normal(size=(18,1464))+1j*rng.normal(size=(18,1464)))/np.sqrt(2)
    rows=[]
    for truth,t in matched.items():
        y=sample(t,noise)
        runs=[fit(y,m,free=True,fast=True) for m in matched.values()]
        a,b,c=runs
        rows.append(dict(truth=truth,i=i,delta=a['nll']-b['nll'],winner=list(matched)[int(np.argmin([r['nll'] for r in runs]))],gain=c['nll']-min(a['nll'],b['nll']),edges=sum(r['edge'] for r in runs)))
    return rows
pairs=[]
with ThreadPoolExecutor(2) as pool:
    for i,rs in enumerate(pool.map(trial,range(200))):
        pairs.extend(rs)
        if i%20==19:print('finished',i+1,flush=True)
write('same_amplitude',pairs)
for k in matched:
    v=[s for s in pairs if s['truth']==k]
    print(k,len(v),sum(s['delta']>0 for s in v),sum(s['winner']==k for s in v),sum(s['edges'] for s in v))
finish('Experiência com desdobramento médio igual','Isolar a capacidade de distinguir a forma dos desdobramentos eliminando o contraste de amplitude entre M3 e M4.',
       '200 vetores de ruído comuns por triplo. Mesma média sinódica de referência, diferentes deslocamentos por modo, perfis simétricos comuns, máscara e ajuste de escala sideral livre. Incluir também sinal uniforme.',
       '600 espectros. Mesmos centros, larguras e amplitudes estimados no GOLF. As contagens entre hipóteses são emparelhadas, sem independência entre perfis.',
       'Avaliar o poder discriminante dos 183 dias sob este modelo de ruído. Não é uma taxa de sucesso universal.',[A/'rotation.py',O/'parameters.npz',source('M3')/'freqs_summary.txt',source('M4')/'freqs_summary.txt',Q/'same_amplitude.csv'])

