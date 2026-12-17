"""Common low-degree diagnostics and a held-out surface check, using archived spectra."""
import csv
import sys
from paths import model_dir
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator

H = Path(__file__).resolve().parents[1]
def rows(p):
    with p.open() as f:
        return list(csv.DictReader(f))

def rms(x):
    return np.sqrt(np.mean(np.square(x)))

def diagnostics(f, orders):
    def one(n):
        d02 = f[n,0]-f[n-1,2]
        d13 = f[n,1]-f[n-1,3]
        d1 = f[n,1]-f[n-1,1]
        d0 = f[n+1,0]-f[n,0]
        r01 = (f[n-1,0]-4*f[n-1,1]+6*f[n,0]-4*f[n,1]+f[n+1,0])/(8*d1)
        r10 = -(f[n-1,1]-4*f[n,0]+6*f[n,1]-4*f[n+1,0]+f[n+1,1])/(8*d0)
        return f[n,0], f[n,1], d02, d13, d02/d1, r01, r10
    return np.array([one(n) for n in orders])

def main(dest):
    obs = {(int(r['n']),int(r['l'])):float(r['centre_uHz'])
           for r in rows(H/'observations/catalog.csv') if r['name']=='cut4'}
    bi = {(int(n),int(l)):v for n,l,v,_ in np.loadtxt(
        H.parent/'meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt')}
    assert len(obs)==36
    def small(f):
        return [np.mean([f[n,l]-f[n-1,l+2] for n in range(15,24)]) for l in (0,1)]
    np.testing.assert_allclose(small(obs)[0],9.674034436344199)
    old = rows(H/'study/acoustic/results.csv')
    prior = rows(H/'study/seismic.csv')
    output = []
    for name in ['M1','M2','M1_fine','H1','T2']:
        data = np.genfromtxt(model_dir(name)/'freqs_summary.txt',names=True,skip_header=5)
        f = {(int(r['n_pg']),int(r['l'])):r['Refreq'] for r in data}
        inertia = {(int(r['n_pg']),int(r['l'])):r['E_norm'] for r in data}
        z = diagnostics(f,range(13,26))
        scores = []
        for source in [obs,bi]:
            t = diagnostics(source,range(16,23))
            for j,k in [(4,0),(5,0),(6,1)]:
                pred = PchipInterpolator(z[:,k],z[:,j],extrapolate=False)(t[:,k])
                scores.append(rms(pred-t[:,j]))
        # Check the earlier eight-point r02 calculation separately.
        n = np.arange(16,24)
        q = [(obs[i,0]-obs[i-1,2])/(obs[i,1]-obs[i-1,1]) for i in n]
        interpolated = PchipInterpolator(z[:,0],z[:,4],extrapolate=False)([obs[i,0] for i in n])
        prev = next(r for r in prior if r['model']==name)
        np.testing.assert_allclose(rms(interpolated-q),float(prev['rms_r02_GOLF']))
        def basis(i):
            x = f[i]/3000
            return np.array([1/x,x**3])/inertia[i]
        train = [(n,1) for n in range(12,26)]
        fit = np.linalg.lstsq([basis(i) for i in train],[bi[i]-f[i] for i in train],rcond=None)[0]
        test = [i for i in obs if i[1]!=1]
        assert len(test)==27 and min(f[i] for i in train)<min(f[i] for i in test)<max(f[i] for i in test)<max(f[i] for i in train)
        def err(i):
            return f[i]+basis(i)@fit-obs[i]
        if name!='M1_fine':
            check = next(r for r in old if r['name']==name and r['method']=='BG12_25')
            np.testing.assert_allclose(rms([err(i) for i in test if i[1]==0]),float(check['rms_centres']))
        short = [(n,1) for n in range(14,24)]
        assert min(f[i] for i in short)<min(f[i] for i in test)<max(f[i] for i in test)<max(f[i] for i in short)
        fit_short = np.linalg.lstsq([basis(i) for i in short],[bi[i]-f[i] for i in short],rcond=None)[0]
        short_rms = rms([f[i]+basis(i)@fit_short-obs[i] for i in test])
        output.append([name,*small(obs),*small(f),*scores,rms([f[i]-obs[i] for i in test]),rms([err(i) for i in test]),
                      *[rms([err(i) for i in test if i[1]==l]) for l in [0,2,3]],short_rms])
    assert np.isfinite(np.array([r[1:] for r in output])).all()
    with dest.open('x') as stream:
        w=csv.writer(stream)
        w.writerow('model GOLF_d02 GOLF_d13 model_d02 model_d13 GOLF_RMS02 GOLF_RMS01 GOLF_RMS10 BiSON_RMS02 BiSON_RMS01 BiSON_RMS10 raw27 BG27 BG0 BG2 BG3 BG27_short'.split())
        w.writerows(output)

if __name__=='__main__':
    main(Path(sys.argv[1]))
