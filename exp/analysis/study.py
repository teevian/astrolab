"""One entry point for the saved solar study. Never overwrite a model."""
import argparse, csv, hashlib, os, shutil, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from paths import ROOT as E, LABELS, model_dir
import golf
import acoustic
sys.path.insert(0,str(E/'scripts'))
from project_log import record_activity

A=E/'analysis'
S=E/'study'
O=E/'observations'
KEYS=list(LABELS.values())
BASU=golf.DATA.parent/'SoundSpeed/basu_09.txt'
MESA=Path(os.environ['MESA_DIR'])
GYRE=Path(os.environ['GYRE_DIR'])/'bin/gyre'
def table(p):
    return np.genfromtxt(p,names=True,skip_header=5,ndmin=1)
def filehash(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def run(script,*args):
    subprocess.run([sys.executable,'-B',A/script,*args],cwd=Path(args[0]).parent,check=True)
def summary(dest):
    obs=np.loadtxt(BASU,skiprows=10)
    fitted=golf.unpack(np.load(O/'parameters.npz')['cut4'])[0]
    rows=[]
    for label,key in LABELS.items():
        p=model_dir(key)
        h=table(p/'LOGS/history.data')[-1]
        z=table(p/'solar.profile')[::-1]
        f=table(p/'freqs_summary.txt')
        ids={(int(q['n_pg']),int(q['l'])):q for q in f}
        assert len(ids)==len(f) and 'termination code: max_age' in (p/'run.log').read_text()
        assert h['star_age']==4.57e9 and abs(h['star_mass']-1)<1e-8
        R=10**h['log_R']
        r=z['radius']/R
        c=PchipInterpolator(r,z['csound'],extrapolate=False)(obs[:,0])
        assert len(c)==37 and np.isfinite(c).all()
        def rms(x):return np.sqrt(np.mean(x*x))
        vals=np.array([[ids[i]['Refreq'] for i in pair] for pair in golf.pairs])
        s=period=omega_err=''
        if key in ['M3','M4']:
            assert filehash(p/'initial.mod')==filehash(E/'engine/precursor/solar.mod')
            s=np.mean([ids[i]['dfreq_rot'] for pair in golf.pairs for i in pair if i[1]])*1000-1e9/(365.25*86400)
            period=2*np.pi/h['surf_avg_omega']/86400
            omega_err=rms(PchipInterpolator(r,z['omega'])(np.linspace(.25,.65,401))*1e9/(2*np.pi)-430)
        Y=h['surface_he3']+h['surface_he4']
        X=h['surface_h1']
        rows.append([key,label,10**h['log_L'],R,Y,(1-X-Y)/X,h['cz_bot_radius']/R,100*rms(obs[:,1]/c-1),
                     np.diff(vals[::2,0]).mean(),rms(vals-fitted),period,s,omega_err])
    golf.write(dest,'model source L_solar R_solar Y_s ZX Rcz_R rms_c_percent Dnu_uHz rms36_uHz period_days synodic_mean_nHz rms430_nHz',rows)

def validate():
    assert (S/'SHA256SUMS').stat().st_size>0
    for line in (S/'SHA256SUMS').read_text().splitlines():
        digest,name=line.split('  ',1)
        if filehash(E.parent/name)!=digest:raise ValueError(name)
    reference=acoustic.indexed(model_dir('M1'))
    for tag in ('guide','double'):
        trial=acoustic.indexed(E/'controls/scan'/tag)
        assert set(k for k,v in trial.items() if 1550<v['Refreq']<4100)==set(reference)
        assert max(abs(trial[k]['Refreq']-v['Refreq']) for k,v in reference.items())<1.e-6
    for kind,upper,expected in [('p',23,.757785),('g',25,83.382615)]:
        base,step=[acoustic.read(E/'controls/core'/(kind+'N'+k)) for k in ('rigid','boron')]
        for field in ('l','n_pg','Refreq'):np.testing.assert_allclose(base[field],step[field],rtol=1.e-10)
        select=(base['l']==1)&(abs(base['n_pg'])>=15)&(abs(base['n_pg'])<=upper)
        assert select.sum()==upper-14
        assert abs(1000*np.mean((step['dfreq_rot']-base['dfreq_rot'])[select])-expected)<1.e-5
    data=golf.read()[1]
    fits=np.load(O/'parameters.npz')
    for mask,gap in [('all',None),('cut4',(153*golf.D,157*golf.D))]:
        y=golf.power(data,gap)[golf.idx]
        a=golf.fit(y/np.median(y,axis=1)[:,None],(.2,.45,.65))
        np.testing.assert_allclose(a.x,fits[mask],atol=1e-5,rtol=0)
    with tempfile.TemporaryDirectory(dir=E) as tmp:
        d=Path(tmp)
        summary(d/'models.csv')
        run('diagnostics.py',d/'diagnostics_bands.csv')
        acoustic.analyse(d/'acoustic')
        for f in d.rglob('*.csv'):
            x,y=[np.genfromtxt(p,delimiter=',',names=True,dtype=None,encoding='utf8') for p in (f,S/f.relative_to(d))]
            for k in x.dtype.names:
                if x[k].dtype.kind in 'fi':
                    np.testing.assert_allclose(x[k],y[k],atol=1e-9,rtol=1e-8)
                else:np.testing.assert_array_equal(x[k],y[k])
    q=list(csv.DictReader((S/'rotation.csv').open()))
    assert len(q)==48 and all(int(v['centres_at_edge'])==0 for v in q)
    for i in range(0,len(q),3):
        a,b,c=q[i:i+3]
        assert [x['model'] for x in (a,b,c)]==['M3','M4','uniform397']
        assert float(a['nll'])>float(b['nll'])>float(c['nll'])
    print('OK · modelos M1–M4, GOLF, Basu, razões, correção de superfície e 16 comparações de rotação')

def build(d,kind):
    place=d/kind
    shutil.copytree(E/'engine'/kind,place)
    with (place/'build.log').open('w') as stream:
        subprocess.run(['make','-C',place/'make'],stdout=stream,stderr=subprocess.STDOUT,check=True)
    assert (place/'star').is_file()
    return place/'star'

def execute(d,exe,log,*args):
    with (d/log).open('w') as stream:
        subprocess.run([exe,*args],cwd=d,stdout=stream,stderr=subprocess.STDOUT,check=True)

def simulate(d,src,star=None):
    d.mkdir()
    for f in ['inlist','history_columns.list','profile_columns.list','initial.mod','gyre.in']:
        if (src/f).is_file():shutil.copy2(src/f,d/f)
    if star:
        execute(d,star,'run.log')
        assert 'termination code: max_age' in (d/'run.log').read_text()
        assert table(d/'LOGS/history.data')[-1]['star_age']==4.57e9
    else:shutil.copy2(src/'solar.mesa',d/'solar.mesa')
    execute(d,GYRE,'gyre.log','gyre.in')
    a=table(d/'freqs_summary.txt')
    b=table(src/'freqs_summary.txt')
    for k in ['l','n_pg']:np.testing.assert_array_equal(a[k],b[k])
    for k in ['Refreq','dfreq_rot','E_norm']:
        if k in a.dtype.names:
            np.testing.assert_allclose(a[k],b[k],rtol=1e-7,atol=1e-7)
    print(src.name,len(a),'modos verificados')

def reproduce(cmd,d,models):
    if cmd=='check-build':
        for k in ('rotation','structure'):build(d,k)
    elif cmd in ('gyre','mesa'):
        binaries={}
        for key in models:
            kind='rotation' if key in ('M3','M4') else 'structure'
            if cmd=='mesa' and kind not in binaries:binaries[kind]=build(d,kind)
            simulate(d/key,model_dir(key),binaries.get(kind))
    elif cmd=='analyse':
        validate()
        summary(d/'models.csv')
        acoustic.analyse(d/'acoustic')
        run('compare_solar.py',d/'comparison')
        run('diagnostics.py',d/'diagnostics_bands.csv')
        run('observations.py',d)
        run('article_check.py',d/'article_fit.csv')
        for p in [d/'estimators.csv',d/'article_fit.csv',d/'diagnostics_bands.csv',d/'models.csv',*(d/'comparison').glob('*.csv')]:
            if p.read_bytes()!=(S/p.name).read_bytes():raise ValueError(p.name)
    elif cmd=='golf':
        run('golf.py',d/'obs')
        run('inject.py',d/'obs','300')
        for name in ('catalog.csv','mc.csv','mc_centres.npy'):
            assert filehash(d/'obs'/name)==filehash(O/name)
    elif cmd=='figures':
        run('article_figures.py',d)
    elif cmd=='calibrate':
        from calibration import calibrate
        exe=build(d,'structure')
        for key in models:calibrate(d,key,exe)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['status','verify','test','check-build','analyse','figures','golf','gyre','mesa','calibrate'])
    parser.add_argument('models',nargs='*',metavar='M1…M4')
    args=parser.parse_args()
    cmd=args.action
    allowed=KEYS[:2] if cmd=='calibrate' else KEYS
    if args.models and (cmd not in ('gyre','mesa','calibrate') or not set(args.models)<=set(allowed) or len(set(args.models))!=len(args.models)):
        parser.error('Modelos inválidos para esta operação.')
    if cmd=='status':
        print('MESA',MESA,(MESA/'data/version_number').read_text().strip(),'GYRE',GYRE,'Python',sys.executable,sep='\n')
        return
    if cmd in ['verify','test']:return validate()
    models=args.models or allowed
    runs=E/'runs'
    runs.mkdir(exist_ok=True)
    d=Path(tempfile.mkdtemp(prefix=cmd+'-',dir=runs))
    print(d,flush=True)
    ok=False
    try:
        reproduce(cmd,d,models)
        ok=True
    finally:
        inputs=[S/'SHA256SUMS',*sorted(A.glob('*.py'))]
        if cmd in ('gyre','mesa','calibrate'):
            inputs.extend(f for key in models for f in model_dir(key).iterdir() if f.name in ('inlist','gyre.in','initial.mod','solar.mesa','history_columns.list','profile_columns.list'))
        outputs=[p for p in d.rglob('*') if p.is_file() and p.suffix in {'.csv','.log','.tex','.in','.txt','.mesa','.pdf','.npy','.profile','.data'}]
        record_activity(category='execution',status='completed' if ok else 'failed',title='Astrolab · '+cmd,
            reason='Verificar ou reproduzir o estudo consolidado.',method=' '.join(sys.argv[1:])+' em '+str(d.relative_to(E.parent)),
            outcome='Execução concluída em diretório novo.' if ok else 'Execução incompleta. Consultar a saída antes de interpretar.',
            article_note='A referência do artigo mantém-se congelada até revisão.',files=inputs+outputs)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Executar sem -O.')
    main()
