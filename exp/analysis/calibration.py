"""Reproduce the two solar calibrations from the recorded initial Jacobian."""
import json, re, shutil, subprocess
import numpy as np
from paths import ROOT as E, model_dir

def calibrate(out,key,exe):
    J=np.array(json.loads((E/'engine/D_jacobian.json').read_text())['J'])
    x=np.array([.270014743445,.018764530730,2.151943498762])
    x-=np.linalg.solve(J,np.log([1.0012415643864239,1.000537019999806,.023103718432976626/.0231]))
    target=.0231
    if key=='M2':
        x=np.array([.261,.015,2.10])
        target=.0181
        J[2,1]*=.0231/target
    for i in range(4):
        d=out/(key+'_'+str(i))
        d.mkdir()
        src=model_dir(key)
        text=(src/'inlist').read_text()
        for field,value in zip(['initial_y','initial_z','Zbase','mixing_length_alpha'],x[[0,1,1,2]]):
            text,n=re.subn(r'(?m)^  '+field+r' = .*$',f'  {field} = {value:.12f}d0',text)
            assert n==1
        (d/'inlist').write_text(text)
        for f in ('history_columns.list','profile_columns.list'):shutil.copy2(src/f,d/f)
        with (d/'run.log').open('w') as stream:
            subprocess.run([exe],cwd=d,stdout=stream,stderr=subprocess.STDOUT,check=True)
        assert 'termination code: max_age' in (d/'run.log').read_text()
        h=np.genfromtxt(d/'LOGS/history.data',skip_header=5,names=True)[-1]
        assert h['star_age']==4.57e9
        X=h['surface_h1']
        Y=h['surface_he3']+h['surface_he4']
        r=np.log([10**h['log_L'],10**h['log_R'],(1-X-Y)/X/target])
        print(key,i,x,r,flush=True)
        if max(abs(r))<.00015:return
        if i:
            dx=x-old
            J+=np.outer(r-prev-J@dx,dx)/np.dot(dx,dx)
        old,prev=x,r
        limit=np.array([.008,.0015,.35])
        x=x-np.clip(np.linalg.solve(J,r),-limit,limit)
    raise RuntimeError('Calibração fora da tolerância após quatro evoluções.')
