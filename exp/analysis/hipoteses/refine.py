"""Refine one MESA control at a time, keeping physics, calibration and initial state."""
import sys, os, re, json, shutil, subprocess, time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
E=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(E/'scripts'))
from project_log import record_activity
root=Path(sys.argv[1]).resolve()
files=json.loads((root/'inputs.json').read_text())
def run(m,kind):
    src=E/'models'/m
    d=root/kind/m
    d.mkdir(exist_ok=False,parents=True)
    family='structure' if m in ('M1','M2') else 'rotation'
    star=(root.parent/files[m]).parent/family/'star'
    gyre=Path(os.environ['GYRE_DIR'])/'bin/gyre'
    env=dict(os.environ,OMP_NUM_THREADS='1',GFORTRAN_UNBUFFERED_ALL='1')
    code='failed'
    started=time.monotonic()
    key='mesh_delta_coeff' if kind=='malha' else 'max_years_for_timestep'
    value=('.70d0' if family=='structure' else '.55d0') if kind=='malha' else ('5d7' if family=='structure' else '1.25d7')
    paths=[src/'inlist',star,gyre,Path(__file__),root/'inputs.json']
    try:
        for name in ['history_columns.list','profile_columns.list','gyre.in','initial.mod']:
            if (src/name).exists():
                shutil.copyfile(src/name,d/name)
                paths.append(src/name)
        t,n=re.subn('(?m)^  '+key+' = .*$',f'  {key} = {value}',(src/'inlist').read_text())
        assert n==1
        (d/'inlist').write_text(t)
        print('start',d,key,value,flush=True)
        for log,cmd in [('run.log',[star]),('gyre.log',[gyre,'gyre.in'])]:
            with (d/log).open('w') as stream:
                subprocess.run(cmd,cwd=d,env=env,stdout=stream,stderr=subprocess.STDOUT,check=True)
            if log=='run.log':assert 'termination code: max_age' in (d/log).read_text()
        assert (d/'freqs_summary.txt').stat().st_size>500
        code='completed'
    finally:
        sec=time.monotonic()-started
        print(code,d,sec,flush=True)
        record_activity(category='execution',status=code,title=f'{m} · teste de {kind}',reason='Distinguir a dependência espacial da sensibilidade ao teto temporal.',method=f'{key}={value}, MESA e GYRE com uma thread. Manter as entradas físicas e o precursor nos rotativos.',outcome=f'{code} em {sec:.1f} s. Sem recalibração. O passo efetivo é adaptativo.',article_note='Controlo de discretização para o caderno de hipóteses.',files=paths+[p for p in d.iterdir() if p.is_file()]+[d/'LOGS/history.data'])
if __name__=='__main__':
    with ThreadPoolExecutor(4) as pool:
        jobs=[pool.submit(run,m,kind) for kind in sys.argv[2:] for m in ['M1','M2','M3','M4']]
        for job in jobs:job.result()
