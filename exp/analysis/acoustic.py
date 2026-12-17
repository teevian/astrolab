"""Rebuild the four published radial series and the Basu profiles."""
import numpy as np
from paths import ROOT, model_dir
from observations import save, load, bison, measures
from scipy.interpolate import PchipInterpolator

def read(path):
    return np.genfromtxt(path/'freqs_summary.txt',names=True,skip_header=5)

def rms(x):return np.sqrt(np.mean(np.square(x)))
def indexed(path):
    z=read(path)
    a={(int(i['n_pg']),int(i['l'])):i for i in z}
    assert len(a)==len(z)
    return a
def surface(z,lo,hi):
    b=bison()
    radial=[(n,0) for n in range(15,24)]
    train=[(n,1) for n in range(lo,hi+1)]
    def basis(keys):
        nu=np.array([z[i]['Refreq'] for i in keys])
        I=np.array([z[i]['E_norm'] for i in keys])
        x=nu/3000
        return nu,np.c_[1/x,x**3]/I[:,None]
    p,X=basis(train)
    obs=np.array([b[k] for k in train])
    r,D=basis(radial)
    assert p.min()<min(r)<max(r)<p.max()
    a=np.linalg.lstsq(X,obs-p,rcond=None)[0]
    return r+D@a,*a
def time_scales(src):
    z=np.loadtxt(src/'solar.mesa',skiprows=1)
    R=float((src/'solar.mesa').open().readline().split()[2])
    r=z[:,1];v=np.sqrt(z[:,9]*z[:,4]/z[:,6])
    assert np.all(np.diff(r)>0) and r[-1]>R
    t=np.r_[0,np.cumsum(.5*np.diff(r)*(1/v[:-1]+1/v[1:]))]
    ph=np.interp(R,r,t)
    return 5e5/ph,5e5/t[-1],1-np.interp(.99*R,r,t)/ph
def analyse(out):
    out.mkdir()
    x=load()
    rows=[];intervals=[];centres=[];profiles=[]
    obs=np.loadtxt(ROOT.parent/'meta/student_project-package_26-27/SoundSpeed/basu_09.txt',skiprows=10)
    for name in ('M1','M2','H1','T2','M1_fine','circular'):
        d=model_dir(name)
        p=np.genfromtxt(d/'solar.profile',names=True,skip_header=5)[::-1]
        h=np.genfromtxt(d/'LOGS/history.data',names=True,skip_header=5)[-1]
        c=PchipInterpolator(p['radius']/10**h['log_R'],p['csound'],extrapolate=False)(obs[:,0])
        assert np.isfinite(c).all()
        profiles.extend([name,r,v,m,(v-m)/m] for (r,v,_),m in zip(obs,c))
        if name in ('M1_fine','circular'):continue
        z=indexed(d)
        radial=np.array([z[i,0]['Refreq'] for i in range(15,24)])
        assert np.all(np.diff(radial)>100)
        limits=time_scales(d)
        for tag,(freq,a,b) in [('raw',(radial,0,0)),('BG12_25',surface(z,12,25)),('BG14_23',surface(z,14,23))]:
            delta=np.diff(freq);err=delta-np.diff(x)
            avg,short,low,high,slope=measures(freq)
            np.testing.assert_allclose(avg,delta.mean())
            rows.append([name,tag,avg,avg-measures(x)[0],rms(err),rms(freq-x),slope,low,high,short,a,b,*limits])
            for i,v in enumerate(freq):centres.append([name,tag,15+i,v,x[i],v-x[i]])
            for i,v in enumerate(delta):intervals.append([name,tag,15+i,v,np.diff(x)[i],err[i]])

    save(out/'results.csv','name method mean delta_mean rms_intervals rms_centres slope mean15_19 mean19_23 mean16_22 a b acoustic_ph acoustic_last fraction_above_99_to_ph',rows)
    save(out/'intervals.csv','name method n_lower model golf difference',intervals)
    save(out/'centres.csv','name method n model golf difference',centres)
    save(out/'profile.csv','name r Basu model residual',profiles)
