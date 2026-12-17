"""Refit the original two-channel, two-calibration data. Compare estimators on fixed modes."""
from pathlib import Path
import numpy as np
import csv,sys
H=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(H))
import golf
def save(p,fields,rows):
    with open(p,'x',newline='') as f:
        w=csv.writer(f);w.writerow(fields.split());w.writerows(rows)
def measures(x):
    n=np.arange(15,24)
    return np.stack([(x[...,j]-x[...,i])/(j-i) for i,j in [(0,8),(1,7),(0,4),(4,8)]]+
        [((x-x.mean(axis=-1,keepdims=True))*(n-19)).sum(axis=-1)/60],axis=-1)
def bison():
    return {(int(n),int(l)):f for n,l,f,e in np.loadtxt(golf.REF/'BiSON_Broomhall2009_quiet.txt')}
def load():
    params=np.load(H/'observations/parameters.npz')
    return golf.unpack(params['cut4'])[0][::2,0]
def main(root):
    X=golf.read()
    rows=[]
    modes=[]
    params=np.load(H/'observations/parameters.npz')
    for j in [1,0,2,3]:
        for mask in ['cut4','all']:
            gap=(golf.sep*golf.D,(golf.sep+4)*golf.D) if mask=='cut4' else None
            p=golf.power(X[j],gap)[golf.idx]
            a=golf.fit(p/np.median(p,axis=1)[:,None],(.2,.45,.65))
            allc=golf.unpack(a.x)[0]
            old=golf.unpack(params[mask+('' if j==1 else '_'+str(j))])[0]
            np.testing.assert_allclose(allc,old,atol=.00005,rtol=0)
            x=allc[::2,0]
            key=f'C{1+j//2}PM{1+j%2}_{mask}'
            print(key,measures(x),flush=True)
            rows.append([key,*measures(x)])
            modes.append([key,*x])
    b=bison()
    z=np.array([b[n,0] for n in range(15,24)])
    rows.append(['BiSON',*measures(z)])
    modes.append(['BiSON',*z])
    mc=np.load(H/'observations/mc_centres.npy')[:,::2,0]
    assert mc.shape==(300,9)
    rows.append(['sigma300',*measures(mc).std(0,ddof=1)])
    save(root/'estimators.csv','series mean15_23 mean16_22 mean15_19 mean19_23 slope15_23',rows)
    save(root/'centres.csv','series '+' '.join(str(i) for i in range(15,24)),modes)
if __name__=='__main__':main(Path(sys.argv[1]))
