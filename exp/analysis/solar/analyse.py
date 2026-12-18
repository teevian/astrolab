"""Run from repo root: python3 exp/analysis/solar/analyse.py OLD NEW OUTPUT [--base]."""
import sys,csv,re,datetime as dt
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'hipoteses'))
import metrics as m
D=Path(sys.argv[2]); output=Path(sys.argv[3])
output.mkdir()
def write(name,rows):
    with (output/(name+'.csv')).open('x') as out:
        w=csv.DictWriter(out,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
f=m.read(D/'f107.csv')
assert list(f['day'])==[(dt.date(1996,4,11)+dt.timedelta(days=i)).isoformat() for i in range(183)]
mask=(f['day']<'1996-09-11')|(f['day']>'1996-09-14')
flux={'quiet':64.,'1996':f['adjusted_sfu'][mask].mean(),'observed':f['observed_sfu'][mask].mean(),
      'full':f['adjusted_sfu'].mean(),'mid':118.,'raw':np.nan}
bi={(r['n'],r['l']):r for r in m.read(D/'bison.csv')}
def catalogue(name,k):
    row=bi[k]
    if name=='raw':return row['raw']
    return row['quiet']+(row['mid']-row['quiet'])*(flux[name]-64)/54
def dnu(y):return np.diff(y,axis=-1).mean(axis=-1)
obs=np.array(list(m.data.values()))
obsdn=dnu(obs[::4])
epoch=[]; shifts=[]
for name,level in flux.items():
    u=np.array([catalogue(name,k) for k in m.keys])
    offset=u-np.array([bi[k]['quiet'] for k in m.keys])
    epoch.append(dict(epoch=name,sfu=level,rms_change=m.rms(offset),rms_golf=m.rms(u-obs),mean_golf=np.mean(u-obs),
                      dnu=dnu(u[::4]),bias=dnu(u[::4])-obsdn))
    for k,j,b,y in zip(m.keys,u,offset,obs):
        shifts.append(dict(epoch=name,n=k[0],l=k[1],bison=j,golf=y,change=b,residual=j-y))
write('epochs',epoch);write('shifts',shifts)
def folders(k):
    yield 'base',m.source(k)
    for name in ['malha','tempo','opal']:
        if name!='opal':yield name+'_fixed',m.source(k,name)
        if '--base' in sys.argv:continue
        root=D/name/k
        if name=='opal':yield name+'_fixed',root/'0'
        yield name,root/(root/'accepted.txt').read_text().strip()
def design(z,ks,law):
    x=np.array([z[i]['Refreq'] for i in ks])/3000
    I=np.array([z[i]['E_norm'] for i in ks])
    assert np.all(I>0)
    if law=='BG2':return np.c_[1/x,x**3]/I[:,None]
    if law=='BG3':return (x**3/I)[:,None]
    if law=='K49':return (x**4.9)[:,None]
    raise ValueError(law)
stars=[]; fits=[]; detail=[]; profiles=[]; draws={};spread=[]
pert=np.random.default_rng(20261218).normal(size=(300,14))
for k in ('M1','M2'):
    for kind,d in folders(k):
        assert 'termination code: max_age' in (d/'run.log').read_text()
        h=m.table(d/'LOGS/history.data');a=h[-1];p=m.table(d/'solar.profile')[::-1]
        assert a['star_age']==4.57e9 and abs(a['star_mass']-1)<1e-8
        X=a['surface_h1'];Y=a['surface_he3']+a['surface_he4'];R=10**a['log_R'];L=10**a['log_L']
        zx=(1-X-Y)/X
        err=np.log([L,R,zx/(.0231 if k=='M1' else .0181)])
        if not kind.endswith('_fixed'):assert np.max(abs(err))<.00015,(kind,k,err)
        def field(name):
            return re.search('(?m)^  '+name+' = (.+)$',(d/'inlist').read_text())[1].strip("'")
        def number(name):return float(field(name).replace('d','e'))
        assert number('initial_z')==number('Zbase')
        assert field('kap_file_prefix')==({'M1':'gs98','M2':'a09'} if kind.startswith('opal') else {'M1':'OP_gs98','M2':'OP_a09_nans_removed_by_hand'})[k]
        cr=m.PCHIP(p['radius']/R,p['csound'],extrapolate=False)(m.basu[:,0])
        assert np.isfinite(cr).all()
        eps=100*(m.basu[:,1]/cr-1)
        for (u,s,_),j,e in zip(m.basu,cr,eps):profiles.append(dict(model=k,run=kind,r=u,obs=s,pred=j,residual_pct=e))
        z=m.modes(d)
        q=m.diagnostics(m.data,range(16,23));r02=m.rms(m.ratios(z)[0](q[:,0])-q[:,4])
        v,shift,y,_,_,_,t,test=m.bg(z,12,25)
        assert [j[1] for j in test]==[0,2,3]*9
        row=dict(model=k,run=kind,iteration=d.name,kap=field('kap_file_prefix'),mesh=number('mesh_delta_coeff'),
          cap_myr=number('max_years_for_timestep')/1e6,Y0=number('initial_y'),Z0=number('initial_z'),alpha=number('mixing_length_alpha'),
          zones=int(a['num_zones']),steps=len(h),L=L,R=R,ZX=zx,max_log=max(abs(err)),Ys=Y,rcz=a['cz_bot_radius']/R,
          sound_pct=m.rms(eps),r02=r02,Dnu=dnu(v[::3]),bias=dnu(v[::3])-obsdn,raw27=m.rms(v-y),bg27=m.rms(v+shift-y))
        if kind=='base':
            base=m.read(m.Q/'modelos_base.csv'); prior=base[base['star']==k][0]
            np.testing.assert_allclose([row['sound_pct'],r02,row['Dnu'],row['raw27'],row['bg27']],[prior[j] for j in ['rms_c','golf02','Dnu','raw27','bg27']],atol=1e-7)
        stars.append(row)
        ymc=m.cpert.reshape(300,-1)[:,[j[1]!=1 for j in m.keys]]
        for cut,(lo,hi) in [('wide',(12,25)),('short',(14,23))]:
            train=[(n,1) for n in range(lo,hi+1)]
            nu=np.array([z[i]['Refreq'] for i in train])
            assert nu.min()<v.min()<v.max()<nu.max()
            for epoch in flux:
                delta=np.array([catalogue(epoch,i) for i in train])-nu
                group=[];preds=[]
                for law in ['BG2','BG3','K49']:
                    A=design(z,train,law); B=design(z,test,law)
                    inv=np.linalg.pinv(A)
                    coeff=inv@delta
                    correction=B@coeff
                    # PRESS residuals give exact single-deletion predictions for linear fits
                    cv=(delta-A@coeff)/(1-np.diag(A@inv))
                    if epoch=='quiet' and cut=='wide':
                        if law=='BG2':np.testing.assert_allclose(correction,shift,atol=1e-8)
                        noise=pert*np.array([bi[i]['squiet'] for i in train])
                        mc=v+correction+noise@inv.T@B.T-ymc
                        draws[k,kind,law]=m.rms(mc,axis=1)
                        for key,raw,change,target in zip(test,v,correction,y):
                            detail.append(dict(model=k,run=kind,law=law,n=key[0],l=key[1],raw=raw,correction=change,golf=target,residual=raw+change-target))
                    residual=v+correction-y
                    result=dict(model=k,run=kind,band=cut,epoch=epoch,law=law,coeff1=coeff[0],coeff2=coeff[1] if len(coeff)>1 else '',
                         loo14_or_10=m.rms(cv),rms27=m.rms(residual),bias=dnu(residual[::3]),rms9=m.rms(residual[::3]))
                    fits.append(result);group.append(result);preds.append(correction)
                rms=[r['rms27'] for r in group];bias=[r['bias'] for r in group]
                spread.append(dict(model=k,run=kind,band=cut,epoch=epoch,rms_min=min(rms),rms_max=max(rms),width=np.ptp(rms),
                  bias_min=min(bias),bias_max=max(bias),mode_spread_rms=m.rms(np.ptp(preds,axis=0))))
pair=[]
for (k,kind,law),values in draws.items():
    if k!='M1':continue
    delta=draws['M2',kind,law]-values
    pair.append(dict(run=kind,law=law,median=np.median(delta),p16=np.percentile(delta,16),p84=np.percentile(delta,84),positive=np.sum(delta>0)))
for name,rows in [('models',stars),('profiles',profiles),('fits',fits),('modes',detail),('spread',spread),('paired_mc',pair)]:
    write(name,rows)
print('GOLF',obsdn,'models',len(stars),'fits',len(fits))
