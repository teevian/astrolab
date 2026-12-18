"""Refit two disjoint 91-day windows with equal gaps, equal FFT grid and the same GOLF likelihood."""
import sys,csv
from pathlib import Path
import numpy as np
from scipy import fft
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'hipoteses'))
import metrics as m
g=m.g
D=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir()
f=m.read(D/'f107.csv')
bi={(a['n'],a['l']):a for a in m.read(D/'bison.csv')}
slope=np.array([(bi[k]['mid']-bi[k]['quiet'])/54 for k in m.keys])
cat=np.array([bi[k]['quiet'] for k in m.keys])
# Exclude the central day and mirror the September cut in window A.
days=91; gap=g.sep-92
keep=np.ones(days,bool);keep[gap:gap+4]=False
F=fft.rfftfreq(days*g.D,g.dt)*1e6
mid=np.rint(g.ref.mean(axis=1)/F[1]).astype(int)
idx=mid[:,None]+np.arange(-141,142)
assert np.all(np.diff(mid)>283)
g.freq=F[idx]
# g.model has a default argument bound to the full 183-day grid.
def loss(x,y,vis=g.VIS):
    mu,dc,p,dg,b,mult=g.model(x,g.freq,vis,grad=True)
    t=y/mu;z=(1-t)/mu
    def inner(a):return np.einsum('ij,ikj->ik',z,a)
    c=inner(dc);h=inner(p)
    jac=np.column_stack([c[:,:2].sum(1),c[:,2:].sum(1),h[:,:2].sum(1),h[:,2:].sum(1),inner(dg).sum(1),(z*b).sum(1)])
    return (np.log(mu)+t).sum(),np.r_[jac.ravel(),(c*mult[:,:,0]).sum()]
g.loss=loss
data=g.read()
rows=[];modes=[];pairs=[]
for i in [1,0,2,3]:
    prev=None
    for start in [0,92]:
        sl=slice(start,start+days)
        v=data[i].reshape(-1,g.D)[sl].copy()
        v-=v[keep].mean();v[~keep]=0
        P=abs(fft.rfft(v.ravel()))**2*2*g.dt/1e6/(keep.sum()*g.D)
        P[[0,-1]]*=.5
        np.testing.assert_allclose(P.sum()*F[1],(v**2).sum()/keep.sum()/g.D,rtol=1e-10)
        y=P[idx];y/=np.median(y,axis=1)[:,None]
        fit=g.fit(y,starts=(.2,.45,.65))
        centre=g.unpack(fit.x)[0].ravel()
        level=f['adjusted_sfu'][sl][keep].mean()
        pred=cat+(level-64)*slope
        series=['C1PM1','C1PM2','C2PM1','C2PM2'][i]
        dn=lambda z:np.diff(z[::4]).mean()
        row=dict(series=series,first=f['day'][start],last=f['day'][start+90],mask=f['day'][start+gap],sfu=level,
                 dnu=dn(centre),expected=dn(pred),rms=m.rms(centre-pred),bounds=np.sum(abs(centre-g.ref.ravel())>1.999))
        rows.append(row);print(row,flush=True)
        for k,b,a in zip(m.keys,centre,pred):
            modes.append(dict(series=series,first=f['day'][start],n=k[0],l=k[1],fit=b,expected=a))
        if prev is not None:
            diff=centre-prev[0];change=pred-prev[1]
            pairs.append(dict(series=series,delta_dn=dn(diff),pred_dn=dn(change),delta_rms=m.rms(diff),pred_rms=m.rms(change),
                             corrected=m.rms(diff-change),delta_radial=m.rms(diff[::4])))
        prev=centre,pred
for name,tab in [('windows',rows),('window_modes',modes),('window_differences',pairs)]:
    with (out/(name+'.csv')).open('x') as stream:
        writer=csv.DictWriter(stream,fieldnames=tab[0].keys());writer.writeheader();writer.writerows(tab)
