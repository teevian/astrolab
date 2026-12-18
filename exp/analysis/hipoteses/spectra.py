"""Additional adiabatic calculations on the new structures. Wait for the entire inlist run."""
from common import *
import subprocess, shutil, time
from concurrent.futures import ThreadPoolExecutor
def one(k):
    src=source(k)
    deadline=time.monotonic()+5400
    # GYRE 7.2.1 prints two timings per degree before completing the catalogue.
    expected=74 if k in K[:2] else 116
    summary=src/'freqs_summary.txt'
    while (not summary.is_file() or len(summary.read_text().splitlines())!=expected+6
           or not (src/'gyre.log').is_file() or (src/'gyre.log').read_text().count('Time elapsed')!=8):
        if time.monotonic()>deadline:raise TimeoutError(k)
        time.sleep(20)
    assert 'termination code: max_age' in (src/'run.log').read_text()
    tasks=[('p','normal'),('g','normal')]
    if k=='M1':tasks+=[('p','rigid'),('p','inner'),('g','rigid'),('g','inner')]
    inputs=[src/'solar.mesa',src/'inlist']
    for kind,rotation in tasks:
        d=D/'spectra'/k/(kind+'_'+rotation)
        d.mkdir(exist_ok=False,parents=True)
        tpl=E/'controls/core'/(kind+'Nrigid')/'gyre.in'
        inputs.append(tpl)
        text=tpl.read_text()
        if kind=='p': text=text.replace('n_freq = 500','n_freq = 1000')
        (d/'gyre.in').write_text(text)
        if rotation=='normal':
            shutil.copyfile(src/'solar.mesa',d/'solar.mesa')
        else:
            lines=(src/'solar.mesa').read_text().splitlines()
            R=float(lines[0].split()[2])
            for i,line in enumerate(lines[1:],1):
                a=line.split()
                assert len(a)==19 and float(a[-1])==0
                factor=2 if rotation=='inner' and float(a[1])/R<.08 else 1
                lines[i]=' '.join(a[:-1]+['%.16E'%(2*np.pi*430e-9*factor)])
            (d/'solar.mesa').write_text('\n'.join(lines)+'\n')
        with (d/'gyre.log').open('w') as stream:
            subprocess.run([Path(os.environ['GYRE_DIR'])/'bin/gyre','gyre.in'],cwd=d,stdout=stream,stderr=subprocess.STDOUT,check=True)
        m=modes(d)
        if kind=='p':
            assert len(fields(m).flatten())==36
            if rotation=='normal':
                np.testing.assert_allclose(fields(m),fields(modes(src)),rtol=0,atol=.000001)
        else:
            assert all((-j,1) in m for j in range(15,26))
        print(k,kind,rotation,len(m),flush=True)
    finish('GYRE · '+k+' · modos p e g','Comparar grelhas, inércias e modos de gravidade em estruturas atuais.',
        'Banda p de 1550 a 4100 microHz com 1000 pontos. Banda g dipolar de 25 a 110 microHz em grelha inversa. M1 também com rotação imposta uniforme e com degrau a 0,08 R.',
        'Catálogos completos nas ordens selecionadas. O desdobramento é perturbativo. A perturbação em M1 não altera o equilíbrio.',
        'As frequências g são previsões, sem identificação observacional.',inputs+sorted(p for p in (D/'spectra'/k).rglob('*') if p.is_file()))
with ThreadPoolExecutor(2) as pool:list(pool.map(one,['M3','M4','M1','M2']))
