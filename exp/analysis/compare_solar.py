"""Cross-check archived solar models on identical observed modes. Write to a new directory."""
from pathlib import Path
import sys
from paths import model_dir
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import minimize
H=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(H))
import golf as g
out=Path(sys.argv[1])
out.mkdir(exist_ok=False)
t=np.load(H/'observations/parameters.npz')
centres=g.unpack(t['cut4'])[0]
mc=np.load(H/'observations/mc_centres.npy')
def ratio(v):
    return (v[...,2::2,0]-v[...,2::2,1])/np.diff(v[...,1::2,0],axis=-1)
def rms(v):
    return np.sqrt(np.mean(v**2,axis=-1))
def pairs(d):
    return np.array([[d[k] for k in pair] for pair in g.pairs])
models={};split={}
for name in ['N','D','M3','M4','D_fine','M1','M2','H1','T2','M1_fine','circular']:
    data=np.genfromtxt(model_dir(name)/'freqs_summary.txt',skip_header=5,names=True)
    models[name]={(int(r['n_pg']),int(r['l'])):r['Refreq'] for r in data}
    assert len(models[name])==len(data)
    if name in ('M3','M4'):
        split[name]={(int(r['n_pg']),int(r['l'])):r['dfreq_rot'] for r in data}
bison=pairs({(int(n),int(l)):v for n,l,v,_ in np.loadtxt(g.REF/'BiSON_Broomhall2009_quiet.txt')})
rows=[]; sims={}
for name,d in models.items():
    freq=pairs(d)
    ns=range(13,26)
    interp=PchipInterpolator([d[n,0] for n in ns],[(d[n,0]-d[n-1,2])/(d[n,1]-d[n-1,1]) for n in ns],extrapolate=False)
    def score(v):
        return rms(interp(v[...,2::2,0])-ratio(v))
    sims[name]=score(mc)
    rows.append([name,np.diff(freq[::2,0]).mean(),rms((freq-centres).flatten()),score(centres),score(bison),score(g.unpack(t['all'])[0])])
    assert np.isfinite(sims[name]).all() and np.isfinite(rows[-1][1:]).all()
g.write(out/'seismic.csv','model Dnu_uHz rms36_uHz rms_r02_GOLF rms_r02_BiSON rms_r02_uncut',rows)
g.write(out/'recovery.csv','first second lower_RMS_first total',[[a,b,int(np.sum(sims[a]<sims[b])),len(mc)] for a,b in [('D','N'),('M1','M2'),('M1','H1'),('H1','T2'),('M4','M3'),('M1_fine','M2'),('D_fine','N')]])
# In the solar frame GYRE gives splitting per m. Subtract orbital rate once.
m,w=g.VIS
slot=[0,0,1,1,1,1]
orbit=1e6/(365.25*86400)
templates={a:np.where(np.array([[k[1] for k in pair] for pair in g.pairs]),pairs(split[a])-orbit,0) for a in ('M3','M4')}
templates['uniform397']=np.full((g.K,2),.397)
def fit(y,s,separate):
    offset=m*s[:,slot,None]
    def objective(x):
        a=x.reshape(g.K,-1)
        c=g.ref+a[:,:2]
        h=np.exp(a[:,2:4])
        bg=np.exp(a[:,5,None])
        gamma=np.exp(a[:,[4,-1 if separate else 4]])[:,slot,None]
        d=2*(g.freq[:,None,:]-c[:,slot,None]-offset)/gamma
        lor=1/(1+d*d)
        p=h[:,slot,None]*w*lor
        mu=bg+p.sum(1)
        z=(1-y/mu)/mu
        def jac(u):
            q=np.einsum('ij,ikj->ik',z,u)
            return np.column_stack((q[:,:2].sum(1),q[:,2:].sum(1)))
        dg=jac(2*p*(1-lor))
        j=np.column_stack((jac(4*p*d*lor/gamma),jac(p),dg[:,0] if separate else dg.sum(1),(z*bg).sum(1)))
        if separate:j=np.column_stack((j,dg[:,1]))
        return (np.log(mu)+y/mu).sum(),j.ravel()
    bounds=[(-2,2)]*2+[(-5,11)]*2+[(np.log(.12),np.log(4)),(-5,3)]
    if separate:bounds.append(bounds[4])
    fits=[]
    for start in ['cut4','null']:
        x=t[start][:-1].reshape(g.K,6)
        if separate:x=np.column_stack((x,x[:,4]))
        x=x.ravel()
        if start=='cut4':
            step=np.sin(np.arange(x.size))*1e-6
            val,j=objective(x)
            np.testing.assert_allclose((objective(x+step)[0]-objective(x-step)[0])/2,step@j,atol=2e-8)
            np.testing.assert_allclose(val,g.loss(np.r_[t[start][:-1],.4],y,(offset/.4,w))[0])
        a=minimize(objective,x,jac=True,bounds=bounds*g.K,method='L-BFGS-B',options={'ftol':1e-11,'maxiter':700,'maxls':45})
        if a.success:fits.append(a)
    best=min(fits,key=lambda a:a.fun)
    return best.fun,int((abs(best.x.reshape(g.K,-1)[:,:2])>1.999).sum()),len(fits)
rows=[]
for i,x in enumerate(g.read()):
    for mask,cut in [('cut4',(153*g.D,157*g.D)),('all',None)]:
        y=g.power(x,cut)[g.idx]
        y/=np.median(y,axis=1)[:,None]
        if i==1 and cut:np.testing.assert_allclose(y,np.load(H/'observations/primary.npz')['y'])
        for separate in [False,True]:
            for name,s in templates.items():
                vals=s[s>0]*1000
                cost,edge,success=fit(y,s,separate)
                if i==1 and cut and not separate and name=='uniform397':
                    np.testing.assert_allclose(cost,16777.542608,rtol=0,atol=.0001)
                rows.append([i,mask,separate,name,vals.min(),vals.mean(),vals.max(),cost,edge,success])
g.write(out/'rotation.csv','channel mask separate_widths model min_nHz mean_nHz max_nHz nll centres_at_edge starts_ok',rows)
