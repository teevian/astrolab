"""Stress-test the catalogue bounds for the radial modes without changing the saved fit."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
B=Path(__file__).resolve().parent
sys.path.insert(0,str(B.parent))
import golf
from observations import save
p=np.load(B.parent/'observations/primary.npz')
power=golf.power(golf.read()[1],(golf.sep*golf.D,(golf.sep+4)*golf.D))[golf.idx]
np.testing.assert_allclose(power/p['scale'],p['y'])
c=golf.unpack(p['x'])[0]
bounds=([(-5,5)]*2+[(-5,11)]*2+[(np.log(.12),np.log(4)),(-5,3)])*golf.K+[(0,.85)]
res=[]
for shift in (-1.,0.,1.):
    x=[]
    for f,y,cent in zip(golf.freq,p['y'],golf.ref):
        hs=[np.mean(y[abs(f-u)<1.5])*1.9 for u in cent]
        x.extend([shift,shift,*np.log(hs),np.log(.9),np.log(.65)])
    a=minimize(golf.loss,np.r_[x,.4],args=(p['y'],),jac=True,method='L-BFGS-B',bounds=bounds,options={'ftol':1.e-11,'maxiter':600,'maxls':45})
    assert a.success
    v=golf.unpack(a.x)[0][::2,0]
    res.append([shift,a.fun,np.max(abs(c[::2,0]-v)),np.diff(v).mean(),*v])
print(res)
save(Path(sys.argv[1]),'start_shift nll max_radial_shift dnu '+' '.join(str(i) for i in range(15,24)),res)
