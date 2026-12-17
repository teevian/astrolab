"""GOLF 1996. All frequency coordinates are cyclic, in microhertz."""
import csv, sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy import fft
from datetime import datetime,timedelta
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/'meta/student_project-package_26-27/DataSeries'
REF=ROOT/'meta/baseres/sun/dados'
D=4320
N=183*D
dt=20
t0=datetime(1996,4,11,0,0,9,500000)
sep=(datetime(1996,9,11)-t0.replace(second=0,microsecond=0)).days
assert sep==153
F=fft.rfftfreq(N,dt)*1e6
df=F[1]
def write(path,header,rows):
    with path.open('x') as stream:
        w=csv.writer(stream)
        w.writerow(header.split())
        w.writerows(rows)
def read():
    x=np.array([np.fromfile(f,sep=' ') for f in sorted(DATA.glob('*.dat'))])
    assert x.shape==(4,N) and np.isfinite(x).all()
    return x
def power(x,cut=None):
    w=np.ones(N)
    if cut is not None:w[cut if len(cut)==1 else slice(*cut)]=0
    z=w*(x-(x*w).sum()/w.sum())
    p=abs(fft.rfft(z))**2*2*dt/1e6/w.sum()
    p[[0,-1]]*=.5
    np.testing.assert_allclose(p.sum()*df,(z*z).sum()/w.sum(),rtol=2e-12)
    return p
def precision(x):
    # Literal information in the ASCII files, independent of the velocity units
    return x!=np.array(['%.6g'%v for v in x],float)
def audit(X,out):
    info=[]; daily=[]; masks=[]
    for i,x in enumerate(X):
        pm=precision(x)
        a,b=np.flatnonzero(pm)[[0,-1]]
        masks.append((a,b+1))
        p=power(x)
        def band(lo,hi):return p[(F>lo)&(F<hi)].mean()
        stamp=lambda j:(t0+timedelta(seconds=int(j)*20)).isoformat()
        info.append([i,(x==0).sum(),x.std(),pm.sum(),a,b,stamp(a),stamp(b),band(0,500)/band(2500,3500),band(2500,3500)/band(6000,8000)])
        for j,y in enumerate(x.reshape(183,D)):
            daily.append([i,j,stamp(j*D)[:10],np.std(y),np.std(np.diff(y)),pm[j*D:(j+1)*D].mean(),(y==0).sum()])
    write(out/'audit.csv','id zeros rms_centred extra_digits first last start end slow_to_p p_to_high',info)
    write(out/'days.csv','id day date std std_diff fraction_extra zeros',daily)
    rows=[]
    for cal,pair in enumerate([X[:2],X[2:]]):
        for day in range(183):
            a,b=pair[:,day*D:(day+1)*D]
            u,v=fft.rfft([a-a.mean(),b-b.mean()]); f=fft.rfftfreq(D,dt)*1e6
            band=(f>=2500)&(f<=3500)
            u,v=u[band],v[band]
            cross=np.vdot(u,v).real
            rows.append([cal+1,day,np.corrcoef(a,b)[0,1],cross/np.linalg.norm(u)/np.linalg.norm(v),cross*2/D**2,np.mean(abs(u)**2+abs(v)**2)/D**2*len(u)])
    write(out/'common.csv','cal day rho rho_p cross_p auto_p',rows)
    return masks
# Fixed centres used only to locate windows and initialise, no Gaussian prior.
laz={(int(n),int(l)):v for n,l,v,_,_ in np.loadtxt(REF/'GOLF_Lazrek1997.csv',delimiter=',',skiprows=1)}
pairs=[((n,l),(n-1,l+2)) for n in range(15,24) for l in [0,1]]
ref=np.array([[laz[k] for k in pair] for pair in pairs])
# Common number of bins for vectorised likelihood. Windows span ~36 uHz.
mid=np.rint(ref.mean(axis=1)/df).astype(int)
idx=mid[:,None]+np.arange(-285,286)
assert (np.diff(mid)>571).all()
freq=F[idx]
K=len(pairs)
def visibility(h2=.634,h3=.400):
    m=np.array([[0,0,-2,0,2,0],[-1,1,-3,-1,1,3]]*9)
    w=np.array([[1.,0,1,h2,1,0],[1.,1,1,h3,h3,1]]*9)
    for sl in [slice(2),slice(2,None)]:w[:,sl]/=w[:,sl].sum(1)[:,None]
    return m[:,:,None],w[:,:,None]
VIS=visibility()
def unpack(x):
    a=x[:-1].reshape(K,6)
    return a[:,:2]+ref,np.exp(a[:,2:4]),np.exp(a[:,4,None]),np.exp(a[:,5,None]),x[-1]
def model(x,f=freq,vis=VIS,grad=False):
    c,h,g,b,s=unpack(x)
    m,w=vis
    # First two slots are the low-degree mode and last four its neighbour
    r=[0,0,1,1,1,1]
    d=(f[:,None,:]-c[:,r,None]-s*m)*(2/g[:,None,:])
    L=1/(1+d*d)
    p=h[:,r,None]*w*L
    mu=b+p.sum(1)
    if not grad:return mu
    dc=4*p*d*L/g[:,None,:]
    return mu,dc,p,2*p*(1-L),b,m
def loss(x,y,vis=VIS):
    mu,dc,p,dg,b,m=model(x,vis=vis,grad=True)
    t=y/mu
    z=(1-t)/mu
    def inner(a):return np.einsum('ij,ikj->ik',z,a)
    c=inner(dc); h=inner(p)
    jac=np.column_stack([c[:,:2].sum(1),c[:,2:].sum(1),h[:,:2].sum(1),h[:,2:].sum(1),inner(dg).sum(1),(z*b).sum(1)])
    return (np.log(mu)+t).sum(),np.r_[jac.ravel(),(c*m[:,:,0]).sum()]
def fit(y,starts=(.23,.46,.65),fixed=None,vis=VIS,x0=None):
    bounds=[(-2,2)]*2+[(-5,11)]*2+[(np.log(.12),np.log(4)),(-5,3)]
    bounds=bounds*K+([(0,.85)] if fixed is None else [(fixed,fixed)])
    if x0 is None:
        init=[]
        for f,p,cent in zip(freq,y,ref):
            h=[np.mean(p[abs(f-c)<1.5])*1.9 for c in cent]
            init+= [0,0,*np.log(h),np.log(.9),np.log(.65)]
        x0=np.r_[init,.4]
    results=[]
    for s in starts:
        x=x0.copy(); x[-1]=s
        a=minimize(loss,x,args=(y,vis),jac=True,method='L-BFGS-B',bounds=bounds,options={'ftol':1.e-11,'maxiter':600,'maxls':45})
        if a.success:results.append(a)
    if not results:raise RuntimeError('No fit converged')
    return min(results,key=lambda a:a.fun)
def sample(x,noise):
    # Independent analytic bands, 8 complex samples/day. The hole mixes bins.
    f=(mid[:,None]+np.arange(-732,732))*df
    y=fft.ifft(noise*np.sqrt(model(x,f)),axis=1)
    y[:,sep*8:(sep+4)*8]=0
    return abs(fft.fft(y,axis=1)[:,732-285:732+286])**2*183/179
def main(out):
    out.mkdir(exist_ok=False,parents=True)
    X=read(); masks=audit(X,out)
    summary=[]; catalog=[]; saved={}
    def one(name,i,cut=None,vis=VIS,fix=None,quick=False):
        p=power(X[i],cut)[idx]
        scale=np.median(p,axis=1)[:,None]
        y=p/scale
        a=fit(y,(.4,) if quick else (.2,.45,.65),fix,vis)
        c,h,g,b,s=unpack(a.x)
        saved[name]=a.x
        if name=='cut4':np.savez(out/'primary.npz',y=y,scale=scale,x=a.x)
        for j,pair in enumerate(pairs):
            for k,(n,l) in enumerate(pair):
                catalog.append([name,n,l,c[j,k],h[j,k]*scale[j,0],g[j,0],b[j,0]*scale[j,0],s,abs(c[j,k]-ref[j,k])>1.999])
        summary.append([name,i,s,a.fun,np.mean(np.diff(c[::2,0])),np.mean(np.diff(c[1::2,0])),np.mean(c[::2,0]-c[::2,1]),(abs(c-ref)>1.999).sum(),a.nit])
        if not quick:print(summary[-1],flush=True)
    gap=(sep*D,(sep+4)*D)
    one('cut4',1,gap)
    one('all',1)
    one('null',1,gap,fix=0)
    one('pred',1,gap,fix=.397)
    for j in [2,3,5]:one('cut'+str(j),1,(sep*D,(sep+j)*D))
    one('12_13',1,((sep+1)*D,(sep+3)*D))
    one('digits',1,masks[1])
    one('zero109',1,np.where(X[1]==0))
    for j in [0,2,3]:
        one('all_'+str(j),j)
        one('cut4_'+str(j),j,gap)
    for h in [.50,.77]:one('height'+str(h),1,gap,visibility(h))
    for j in range(0,180,4):
        if j+4<=sep or j>=sep+5:one('control'+str(j),1,(j*D,(j+4)*D),quick=True)
    write(out/'fits.csv','name id s_uHz nll D0 D1 d02 edge_count iterations',summary)
    write(out/'catalog.csv','name n l centre_uHz H_sum FWHM_uHz background s_uHz bound',catalog)
    np.savez(out/'parameters.npz',**saved)
if __name__=='__main__':main(Path(sys.argv[1]))
