"""One row per evolution and resolution. MESA and GYRE outputs must exist and pass checks."""
from common import *
from diagnostics import diagnostics
from scipy.integrate import cumulative_trapezoid
import re
obsfile=g.DATA.parent/'SoundSpeed/basu_09.txt'
basu=np.loadtxt(obsfile,skiprows=10)
bifile=g.REF/'BiSON_Broomhall2009_quiet.txt'
bi={(int(n),int(l)):(v,s) for n,l,v,s in np.loadtxt(bifile)}
keys=[i for pair in g.pairs for i in pair]
obs=g.unpack(np.load(O/'parameters.npz')['cut4'])[0]
data=dict(zip(keys,obs.flat))
bdict={i:b[0] for i,b in bi.items()}
real=np.load(O/'mc_centres.npy')
assert real.shape==(300,18,2)
cpert=obs+real-real.mean(axis=0)
def get_series(a,l):
    return a[l%2::2,l//2]
def times(d):
    h=np.loadtxt(d/'solar.mesa',skiprows=1)
    r=h[:,1]
    R=float((d/'solar.mesa').open().readline().split()[2])
    c=np.sqrt(h[:,9]*h[:,4]/h[:,6])
    assert np.all(np.diff(r)>0) and r[-1]>R
    t=cumulative_trapezoid(1/c,r,initial=0)
    return r/R,t
def get_modes(k,kind):
    d=source(k,kind)
    if kind=='base':
        # The same auxiliary grid is used for all four stars; the native search is checked separately.
        return modes(D/'spectra'/k/'p_normal')
    return modes(d)
def bg(z,lo,hi):
    def design(ks):
        v=np.array([z[i]['Refreq'] for i in ks])
        inertia=np.array([z[i]['E_norm'] for i in ks]); x=v/3000
        return v,np.c_[1/x,x**3]/inertia[:,None]
    train=[(n,1) for n in range(lo,hi+1)]
    test=[i for i in keys if i[1]!=1]
    nu,X=design(train); v,B=design(test)
    assert nu.min()<v.min()<v.max()<nu.max() and np.linalg.matrix_rank(X)==2
    fit=np.linalg.lstsq(X,np.array([bi[i][0] for i in train])-nu,rcond=None)[0]
    return v,B@fit,np.array([data[i] for i in test]),fit,X,B,train,test
def ratios(z):
    f={i:v['Refreq'] for i,v in z.items()}
    tab=diagnostics(f,range(13,26))
    return [PCHIP(tab[:,k],tab[:,j],extrapolate=False) for j,k in [(4,0),(5,0),(6,1)]]
def report(kind):
    stars=[];freq=[];profiles=[];errors=[];traces=[];inputs=[]
    for k in K:
        d=source(k,kind)
        inputs.extend([d/t for t in ['inlist','solar.mesa','run.log','gyre.in','LOGS/history.data','solar.profile','freqs_summary.txt']])
        assert 'termination code: max_age' in (d/'run.log').read_text()
        h=table(d/'LOGS/history.data'); p=table(d/'solar.profile')[::-1]
        a=h[-1];assert a['star_age']==4.57e9 and abs(a['star_mass']-1)<1e-8
        if k in K[2:]: assert sha(d/'initial.mod')==sha(E/'engine/precursor/solar.mod')
        for q in ['initial_y','initial_z','Zbase','mixing_length_alpha','max_age','do_element_diffusion','kap_file_prefix','initial_zfracs']:
            pattern='(?m)^  '+q+' = (.+)$'
            assert re.search(pattern,(d/'inlist').read_text())[1]==re.search(pattern,(E/'models'/k/'inlist').read_text())[1]
        native=modes(d); z=get_modes(k,kind)
        if kind=='base':
            inputs.extend([D/'spectra'/k/'p_normal/freqs_summary.txt',D/'spectra'/k/'g_normal/freqs_summary.txt'])
            assert len(z)==74
            previous=table(E/'models'/k/'freqs_summary.txt')
            inputs.append(E/'models'/k/'freqs_summary.txt')
            old={(int(r['n_pg']),int(r['l'])):r for r in previous}
            assert set(native)==set(old)
        v=fields(native)
        scan=np.max(np.abs(v-fields(z)))
        assert scan<1.e-6
        X=a['surface_h1'];Y=a['surface_he3']+a['surface_he4'];R=10**a['log_R']
        r=p['radius']/R
        np.testing.assert_allclose(np.sqrt(p['gamma1']*10**(p['logP']-p['logRho'])),p['csound'],rtol=1.e-8)
        cr=PCHIP(r,p['csound'],extrapolate=False)(basu[:,0])
        assert np.isfinite(cr).all()
        eps=100*(basu[:,1]/cr-1)
        for (u,s,e),j,err in zip(basu,cr,eps):
            profiles.append(dict(star=k,r=u,cobs=s,cmodel=j,resid_pct=err))
        leave=np.array([rms(np.delete(eps,i)) for i in range(len(eps))])
        rad,t=times(d)
        T=np.interp(1,rad,t)
        n=np.arange(15,24);x=v[::2,0];dnu=np.diff(x).mean()
        row=dict(star=k,native=len(native),zones=int(a['num_zones']),steps=len(h),age=a['star_age'],
            dtmax_Myr=np.diff(h['star_age']).max()/1e6,R=R,L=10**a['log_L'],Teff=10**a['log_Teff'],Y=Y,ZX=(1-X-Y)/X,
            rz=a['cz_bot_radius']/R,Xc=a['center_h1'],Tc=10**a['log_cntr_T']/1e6,rhoc=10**a['log_cntr_Rho'],
            rms_c=rms(eps),rms_omit=rms(eps[(basu[:,0]<.65)|(basu[:,0]>.75)]),jack_lo=leave.min(),jack_hi=leave.max(),
            peak=eps[np.argmax(abs(eps))],peak_r=basu[np.argmax(abs(eps)),0],
            T=T,Tatm=t[-1],outer=T-np.interp(.99,rad,t),asym=5e5/T,atm=5e5/t[-1],Dnu=dnu,scaled=dnu*R**1.5,
            error36=rms(v-obs),radial=rms(x-obs[::2,0]),err8=rms(np.diff(x-obs[::2,0])),
            d02=np.mean(v[::2,0]-v[::2,1]),d13=np.mean(v[1::2,0]-v[1::2,1]),
            delta_scan=scan if kind=='base' else '',delta_saved=max(abs(native[i]['Refreq']-old[i]['Refreq']) for i in old) if kind=='base' else '')
        for l in range(4):row['D'+str(l)]=np.diff(get_series(v,l)).mean()
        rb=ratios(z)
        for cat,b in [('golf',data),('bison',bdict)]:
            q=diagnostics(b,range(16,23))
            for fun,j,l,name in zip(rb,[4,5,6],[0,0,1],['02','01','10']):
                pred=fun(q[:,l])
                assert np.isfinite(pred).all()
                row[cat+name]=rms(pred-q[:,j])
                for i,(p1,o1) in enumerate(zip(pred,q[:,j])):
                    errors.append(dict(star=k,cat=cat,ratio='r'+name,n=16+i,pred=p1,obs=o1))
        if 'E_norm' in next(iter(z.values())).dtype.names:
            vtest,gain,ob,bfit,XX,B,train,test=bg(z,12,25)
            err=vtest+gain-ob
            row.update(bg27=rms(err),raw27=rms(vtest-ob),bg0=rms(err[::3]),bg2=rms(err[1::3]),bg3=rms(err[2::3]),
                       a1=bfit[0],a3=bfit[1],bgshort=rms(vtest+bg(z,14,23)[1]-ob))
            for j,i in enumerate(test):
                traces.append(dict(star=k,n=i[0],l=i[1],GOLF=ob[j],raw=vtest[j],delta=gain[j],corrected=vtest[j]+gain[j]))
        if k in K[2:]:
            u=PCHIP(r,p['omega']*1e9/(2*np.pi))(np.linspace(.25,.65,401))
            s=fields(native,'dfreq_rot')*1000
            syn=s[np.array([[i[1]!=0 for i in pair] for pair in g.pairs])]-orbit*1000
            assert syn.size==27
            row.update(day=2*np.pi/a['surf_avg_omega']/86400,J=a['total_angular_momentum']/1e48,center=a['center_omega']*1e9/(2*np.pi),
                       rms430=rms(u-430),mean_rad=u.mean(),smean=syn.mean(),smin=syn.min(),smax=syn.max(),Li=12+np.log10(a['surface_li7']/7/X))
            for l in (1,2,3):
                row['low'+str(l)]=1000*np.mean([native[j,l]['dfreq_rot'] for j in range(8,16)])-orbit*1000
        if kind=='base':
            grav=modes(D/'spectra'/k/'g_normal')
            periods=np.array([1.e6/grav[-j,1]['Refreq'] for j in range(15,26)])
            row['periodgap']=np.polyfit(np.arange(15,26),periods,1)[0]
            row['gmean']=1000*np.mean([grav[-j,1]['dfreq_rot'] for j in range(15,26)])
        for nn,ll in keys:
            f=native[nn,ll]['Refreq']
            freq.append(dict(star=k,n=nn,l=ll,gyre=f,GOLF=data[nn,ll],BISON=bi[nn,ll][0],err=f-data[nn,ll],s_sid_nHz=float(native[nn,ll]['dfreq_rot'])*1000 if k in K[2:] and ll else ''))
        stars.append(row)
    cols=list(dict.fromkeys(i for row in stars for i in row))
    write('modelos_'+kind,[{i:row.get(i,'') for i in cols} for row in stars])
    for name,rows in [('modos',freq),('som',profiles),('razoes',errors),('superficie',traces)]:write(name+'_'+kind,rows)
    print(kind,[(r['star'],r['Dnu'],r['rms_c'],r.get('smean',''),r.get('bg27','')) for r in stars])
    finish('Análise de quatro modelos · '+kind,'Recalcular os diagnósticos diretamente dos perfis e espectros da campanha.',
        'Basu com PCHIP, 36 centros, razões 16–22 em frequência, coeficientes Ball–Gizon por dipolos BiSON e 27 modos de teste onde há inércias. Rotação sideral e sinódica separadas.',
        'Verificações de idade, massa e som concluídas. Os resultados de cada resolução ficam em tabelas distintas.',
        'As comparações válidas são internas aos pares. A dispersão entre resoluções não é um intervalo de confiança.',inputs+[bifile,obsfile,O/'parameters.npz',E/'analysis/diagnostics.py']+sorted(Q.glob('*_'+kind+'.csv')))
if __name__=='__main__':
    for kind in sys.argv[2:]:report(kind)

