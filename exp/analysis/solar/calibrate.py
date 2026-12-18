"""One independent solar calibration per numerical control and OPAL mixture."""
from pathlib import Path
import numpy as np
import subprocess, os, sys, re, json, shutil, traceback
from concurrent.futures import ThreadPoolExecutor
A=Path(__file__).resolve().parent
E=A.parents[1]
sys.path.insert(0,str(E/'scripts'))
from project_log import record_activity
B=E/'runs/verificacao-20261217'
D=Path(sys.argv[1]).resolve()
star=B/'base/structure/star'
gyre=Path(os.environ['GYRE_DIR'])/'bin/gyre'
jac=E/'engine/D_jacobian.json'
fields=['initial_y','initial_z','mixing_length_alpha']
def residual(d,target):
    assert 'termination code: max_age' in (d/'run.log').read_text()
    h=np.genfromtxt(d/'LOGS/history.data',skip_header=5,names=True)[-1]
    assert h['star_age']==4.57e9 and abs(h['star_mass']-1)<1e-8
    X=h['surface_h1']
    return np.log([10**h['log_L'],10**h['log_R'],(1-X-h['surface_he3']-h['surface_he4'])/X/target])
def run(cmd,d,name):
    with (d/name).open('x') as out:
        subprocess.run(cmd,cwd=d,stdout=out,stderr=subprocess.STDOUT,check=True,env=dict(os.environ,OMP_NUM_THREADS='1',GFORTRAN_UNBUFFERED_ALL='1'))
def one(pair, replay=None):
    kind,k=pair
    src=B/('base' if kind=='opal' else kind)/k
    root=D/kind/k
    root.mkdir(exist_ok=False,parents=True)
    t=(src/'inlist').read_text()
    target=.0231 if k=='M1' else .0181
    J=np.array(json.loads(jac.read_text())['J'])
    J[2,1]*=.0231/target
    x=np.array([float(re.search('(?m)^  '+f+' = (.+)$',t)[1].replace('d','e')) for f in fields])
    if kind=='opal':
        prefix='gs98' if k=='M1' else 'a09'
        t=re.sub('(?m)^  kap_file_prefix = .*$',f"  kap_file_prefix = '{prefix}'",t)
    else:
        prev=residual(src,target)
        old=x.copy()
        x=x-np.linalg.solve(J,prev)
    for i in range(7):
        d=root/str(i)
        if replay is not None and (replay/str(i)/'result.json').is_file():
            last=replay/str(i)
            saved=json.loads((last/'result.json').read_text())
            np.testing.assert_allclose(x,saved['x'],rtol=0,atol=1.e-13)
            r=residual(last,target)
            np.testing.assert_allclose(r,saved['r'],rtol=0,atol=1.e-13)
            assert not saved['accepted']
            if i or kind!='opal':
                dx=x-old
                J+=np.outer(r-prev-J@dx,dx)/np.dot(dx,dx)
            old,prev=x.copy(),r.copy()
            x-=np.clip(np.linalg.solve(J,r),[-.008,-.0015,-.35],[.008,.0015,.35])
            continue
        d.mkdir()
        state='failed'
        msg='Erro de execução'
        try:
            text=t
            for key,v in zip(fields+['Zbase'],x[[0,1,2,1]]):
                text,n=re.subn('(?m)^  '+key+' = .*$',f'  {key} = {v:.12f}d0',text)
                assert n==1
            (d/'inlist').write_text(text)
            for name in ('history_columns.list','profile_columns.list','gyre.in'):
                shutil.copyfile(src/name,d/name)
            if replay is not None and (replay/str(i)/'inlist').is_file():
                assert text==(replay/str(i)/'inlist').read_text()
            print('start',kind,k,i,x,flush=True)
            run([star],d,'run.log')
            r=residual(d,target)
            good=bool(max(abs(r))<.00015)
            msg=f'Resíduos logarítmicos L, R, Z/X {r.tolist()}.'
            print(kind,k,i,msg,flush=True)
            if good or i==0 and kind=='opal':
                run([gyre,'gyre.in'],d,'gyre.log')
                z=np.genfromtxt(d/'freqs_summary.txt',skip_header=5,names=True)
                assert 'Time elapsed' in (d/'gyre.log').read_text() and len(set(zip(z['n_pg'],z['l'])))==len(z) and np.isfinite(z['Refreq']).all()
                assert {(n,l) for n in range(14,25) for l in range(4)}<=set(zip(z['n_pg'],z['l']))
                msg+=f' GYRE com {len(z)} modos.'
            (d/'result.json').write_text(json.dumps(dict(r=r.tolist(),x=x.tolist(),accepted=good),indent=2))
            state='completed'
            if good:
                (root/'accepted.txt').write_text(str(i))
                return
            if i or kind!='opal':
                dx=x-old
                J+=np.outer(r-prev-J@dx,dx)/np.dot(dx,dx)
            old,prev=x.copy(),r.copy()
            x-=np.clip(np.linalg.solve(J,r),[-.008,-.0015,-.35],[.008,.0015,.35])
        except Exception as exc:
            msg+=repr(exc)
            traceback.print_exc()
            raise
        finally:
            record_activity(category='execution',status=state,title=f'{kind} {k} · calibração {i}',reason='Separar os efeitos da resolução, das opacidades e do reajuste solar.',method=f'Broyden, uma thread, idade 4,57 Gyr, alvos 1, 1, {target}, módulo do logaritmo inferior a 0,00015. Sem dados sísmicos no ajuste.',outcome=msg,article_note='Apenas soluções dentro das três tolerâncias entram no contraste recalibrado. Os ensaios OPAL iniciais medem o efeito a parâmetros fixos.',files=[__file__,star,gyre,jac,src/'inlist',src/'LOGS/history.data',*sorted(p for p in d.iterdir() if p.is_file()),d/'LOGS/history.data'])
    raise RuntimeError(pair)
if __name__=='__main__':
    if sys.argv[2:3]==['--resume']:
        kind,k=sys.argv[3:5]
        one((kind,k),Path(sys.argv[5]).resolve()/kind/k)
        sys.exit(0)
    jobs=[(v,k) for v in (sys.argv[2:] or ['opal','malha','tempo']) for k in ('M1','M2')]
    with ThreadPoolExecutor(max_workers=6) as pool:
        tasks=[pool.submit(one,j) for j in jobs]
        for t in tasks:t.result()
