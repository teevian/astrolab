"""Reproduce the four solar models, then vary space and time independently.

Run in the project environment. Every evolution goes into a new directory.
Usage: python3 campaign.py NEW_RUN GOLF_OBS
       python3 campaign.py NEW_RUN --run base malha tempo
"""
from pathlib import Path
import argparse, sys, os, time, json
from concurrent.futures import ThreadPoolExecutor, as_completed

H=Path(__file__).resolve().parent
E=H.parents[1]
sys.path[:0]=[str(E/'analysis'),str(E/'scripts')]
import study
from project_log import record_activity
models=('M1','M2','M3','M4')

def prepare(root,obs):
    obs=obs.resolve()
    assert (obs/'catalog.csv').is_file()
    assert root.parent==E/'runs'
    conf={k:str((root/'base'/k).relative_to(root.parent)) for k in models}
    conf['GOLF']=str(obs.relative_to(root.parent))
    root.mkdir(exist_ok=True)
    with (root/'inputs.json').open('x') as out:
        json.dump(conf,out,indent=2)
    print(conf)

def evolve(root,k):
    src=E/'models'/k
    folder=root/'base'/k
    family='structure' if k in models[:2] else 'rotation'
    star=folder.parent/family/'star'
    status='failed'
    started=time.monotonic()
    try:
        print('MESA',k,flush=True)
        study.simulate(folder,src,star)
        assert 'Time elapsed' in (folder/'gyre.log').read_text()
        status='completed'
    finally:
        sec=time.monotonic()-started
        print(k,status,round(sec,1),flush=True)
        paths=[H/'campaign.py',E/'analysis/study.py',root/'inputs.json',star,study.GYRE,
               star.parent/'build.log',*(star.parent/'src').glob('*.f90'),star.parent/'make/makefile']
        paths += [p for p in src.iterdir() if p.name in ('inlist','gyre.in','initial.mod',
                   'history_columns.list','profile_columns.list','freqs_summary.txt')]
        paths += [p for p in folder.iterdir() if p.is_file()]+[folder/'LOGS/history.data']
        record_activity(category='execution',status=status,title=k+' · repetição MESA e GYRE',
            reason='Repetir a evolução na instalação local e testar a identidade dos modos.',
            method='Parâmetros calibrados em exp/models. Duas threads por evolução. M3 e M4 retomam o mesmo precursor. Comparar ordens, graus e valores dos catálogos com study.simulate.',
            outcome=f'{status} em {sec:.1f} s. Sem nova calibração. Pasta {folder.relative_to(E)}.',
            article_note='A análise quantitativa usa apenas modelos que passam o controlo de idade, massa e catálogo.',files=paths)

def run(root,variants):
    import refine
    assert refine.root==root
    os.environ.update(OMP_NUM_THREADS='2',GFORTRAN_UNBUFFERED_ALL='1')
    if 'base' in variants:
        (root/'base').mkdir()
        for family in ['structure','rotation']:
            study.build(root/'base',family)
        with ThreadPoolExecutor(4) as pool:
            jobs=[pool.submit(evolve,root,k) for k in models]
            for job in as_completed(jobs):job.result()
    others=[v for v in variants if v!='base']
    if others:
        # Keep a single thread per control. Run the longer cases first.
        with ThreadPoolExecutor(5) as pool:
            jobs=[pool.submit(refine.run,k,v) for k in ('M1','M2','M3','M4') for v in others]
            for job in as_completed(jobs):job.result()
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path)
    parser.add_argument('obs',nargs='?',type=Path)
    parser.add_argument('--run',nargs='+',choices=['base','malha','tempo'])
    options=parser.parse_args()
    root=options.root.resolve()
    if options.obs:prepare(root,options.obs)
    if options.run:run(root,options.run)
