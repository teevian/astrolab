"""Disentangle tabulated opacity at identical nodes from the response of the evolved solar profiles."""
import csv,os,sys,hashlib
from pathlib import Path
import numpy as np
B,D=map(Path,sys.argv[1:3])
kap=Path(os.environ['MESA_DIR'])/'data/kap_data'
files={};rows=[]
def read(prefix,x,z):
    p=kap/f'{prefix}_z{z}_x{x}.data'
    files[p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
    lines=p.read_text().splitlines()
    h=np.fromstring(lines[2],sep=' ')
    assert (h[2:4]==[x,z]).all()
    density=np.fromstring(lines[5],sep=' ')
    values=np.loadtxt(p,skiprows=7)
    assert values.shape==(h[7],h[4]+1)
    return {(round(t,4),r):v for t,*k in values if 6.2<=t<=7.25 for r,v in zip(density,k) if -2.25<=r<=-1}
for model,op,opal in [('M1','OP_gs98','gs98'),('M2','OP_a09_nans_removed_by_hand','a09')]:
    p=np.genfromtxt(B/'base'/model/'solar.profile',skip_header=5,names=True)
    for radius,x in [(.1,.5),(.4,.7),(.7,.7)]:
        a=p[np.argmin(abs(p['radius']-radius))]
        logT=a['logT'];logR=a['logRho']-3*logT+18
        for z in [.01,.02]:
            u=read(op,x,z);v=read(opal,x,z)
            key=min(u.keys()&v.keys(),key=lambda k:((k[0]-logT)/.025)**2+((k[1]-logR)/.25)**2)
            assert abs(key[0]-logT)<.03 and abs(key[1]-logR)<.13
            assert -3<u[key]<3 and -3<v[key]<3
            rows.append(dict(model=model,radius=radius,profile_logT=logT,profile_logR=logR,
              X=x,Z=z,logT=key[0],logR=key[1],log_op=u[key],log_opal=v[key],change_pct=100*np.expm1(np.log(10)*(v[key]-u[key]))))
with (D/'opacity_nodes.csv').open('x') as out:
    w=csv.DictWriter(out,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
with (D/'kap.sha256').open('x') as out:
    for name,value in sorted(files.items()):print(value,'',name,file=out)
