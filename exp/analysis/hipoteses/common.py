"""Access only the files produced by the designated campaign and the original observations."""
from pathlib import Path
import numpy as np
import sys, csv, json, os, hashlib
from scipy.interpolate import PchipInterpolator as PCHIP
A=Path(__file__).resolve().parent
E=A.parents[1]
META=E.parent/'meta'
sys.path[:0]=[str(E/'analysis'),str(E/'scripts')]
import golf as g
from project_log import record_activity
D=Path(sys.argv[1]).resolve()
conf=json.loads((D/'inputs.json').read_text())
K=['M1','M2','M3','M4']
O=D.parent/conf['GOLF']
Q=D/'resultados'
Q.mkdir(exist_ok=True)
def source(k,kind='base'):
    return D.parent/conf[k] if kind=='base' else D/kind/k
def table(path): return np.genfromtxt(path,skip_header=5,names=True,ndmin=1)
def read(path):return np.genfromtxt(path,delimiter=',',names=True,dtype=None,encoding='utf8',ndmin=1)
def write(stem,rows):
    rows=list(rows)
    with (Q/(stem+'.csv')).open('x') as stream:
        w=csv.DictWriter(stream,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rms(x,axis=None):return np.sqrt(np.mean(np.square(x),axis=axis))
def modes(d):
    assert 'Time elapsed' in (d/'gyre.log').read_text(),d
    data=table(d/'freqs_summary.txt')
    m={(int(r['n_pg']),int(r['l'])):r for r in data}
    assert len(m)==len(data) and all(np.isfinite(data['Refreq']))
    return m
def fields(m,field='Refreq'):return np.array([[m[i][field] for i in pair] for pair in g.pairs])
orbit=1e6/(365.25*86400)
def finish(title,reason,method,result,note,files):
    print(record_activity(category='analysis',title=title,reason=reason,method=method,outcome=result,article_note=note,
    files=[D/'inputs.json',A/'common.py',Path(sys.argv[0]).resolve(),*files]),flush=True)
