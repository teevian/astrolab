"""Audit MESA and GYRE calculations independently of the page layout."""
from metrics import *

def inspect(check_only=False):
    paths=[]; audit=[]
    ref=json.loads((D.parent/'ensaio-20261217/inputs.json').read_text())
    for name in ['catalog.csv','mc.csv','mc_centres.npy']:
        assert sha(O/name)==sha(D.parent/ref['GOLF']/name)
        paths += [O/name,D.parent/ref['GOLF']/name]
    for kind in ('base','malha','tempo'):
        rows=read(Q/f'modelos_{kind}.csv')
        assert list(rows['star'])==K
        for k,r in zip(K,rows):
            d=source(k,kind)
            text=(d/'run.log').read_text()
            assert 'termination code: max_age' in text and 'version_number r24.08.1' in text
            for file in ('solar.profile','solar.mod','solar.mesa','gyre.in','inlist','LOGS/history.data','run.log','gyre.log','freqs_summary.txt'):
                assert (d/file).stat().st_size>0
                paths.append(d/file)
            f=(d/'inlist').read_text()
            original=(E/'models'/k/'inlist').read_text()
            changed=[(a,b) for a,b in zip(original.splitlines(),f.splitlines()) if a!=b]
            assert len(original.splitlines())==len(f.splitlines())
            assert len(changed)==int(kind!='base')
            if changed:
                key='mesh_delta_coeff' if kind=='malha' else 'max_years_for_timestep'
                assert all(x.strip().startswith(key+' =') for x in changed[0])
            assert sha(d/'gyre.in')==sha(E/'models'/k/'gyre.in')
            if k in K[2:]:
                assert sha(d/'initial.mod')==sha(E/'engine/precursor/solar.mod')
            assert 'gyre [7.2.1]' in (d/'gyre.log').read_text()
            assert (d/'gyre.log').read_text().count('Time elapsed')==8
            z=modes(d); model=table(d/'LOGS/history.data')
            assert model[-1]['star_age']==4.57e9 and abs(model[-1]['star_mass']-1)<1e-8
            np.testing.assert_array_less(0,np.diff(model['star_age']))
            assert len(z)==(74 if k in K[:2] else 116)
            radial=np.array([z[i,0]['Refreq'] for i in range(15,24)])
            assert abs((radial[-1]-radial[0])/8-r['Dnu'])<1e-10
            old=D.parent/ref[k]
            frequencies=modes(old)
            assert set(z)==set(frequencies)
            maximum=max(abs(v['Refreq']-frequencies[i]['Refreq']) for i,v in z.items())
            if kind=='base':
                assert maximum<1.e-6
                for mode in ('p_normal','g_normal'):
                    q=D/'spectra'/k/mode
                    assert sha(q/'solar.mesa')==sha(d/'solar.mesa')
                    assert 'gyre [7.2.1]' in (q/'gyre.log').read_text()
                    assert len(modes(q))>0
                    paths.extend([q/'gyre.log',q/'freqs_summary.txt'])
                paths.append(old/'freqs_summary.txt')
            audit.append(dict(run=kind,model=k,age_yr=r['age'],mass_solar=model[-1]['star_mass'],
                        history_rows=len(model),zones=int(model[-1]['num_zones']),modes=len(z),
                        Dnu_uHz=r['Dnu'],maximum_shift_vs_archived_base_uHz=maximum,
                        structure_sha256=sha(d/'solar.mesa'),frequencies_sha256=sha(d/'freqs_summary.txt')))
        paths.append(Q/f'modelos_{kind}.csv')
    for kind in ('base','malha','tempo'):
        rc=read(Q/f'rotation_{kind}.csv')
        assert len(rc)==(96 if kind=='base' else 12)
        assert np.isfinite(rc['nll']).all() and (rc['edge']==0).all()
        paths.append(Q/f'rotation_{kind}.csv')
    if check_only:
        with (Q/'auditoria.csv').open() as stream:
            expected = list(csv.DictReader(stream))
        assert expected == [{key: str(value) for key, value in row.items()} for row in audit]
    else:
        write('auditoria', audit)
    print('Validated',len(audit),'MESA/GYRE runs,',sum(t['modes'] for t in audit),'native frequencies.')
    if check_only:
        return
    finish('Auditoria dos doze cálculos solares','Evitar a mistura de conjuntos incompletos e de valores anteriores.',
            'Verificar versões, ficheiros, idades, massas, chaves de modos, dois extremos radiais, igualdade dos perfis usados pelo GYRE, precursor, alterações de parâmetros e catálogo GOLF.',
            'Verificações concluídas. Os desvios de frequência são máximos absolutos em relação à base arquivada, não limites de erro físico.',
            'Os controlos de malha e tempo ficam identificados separadamente.',paths+[Q/'auditoria.csv'])
if __name__=='__main__':
    if sys.argv[2:] not in ([], ['--check']):
        raise SystemExit('audit_run.py CAMPAIGN [--check]')
    inspect('--check' in sys.argv)
