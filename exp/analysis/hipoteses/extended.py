"""Held-out radial differences and a three-way test with matched mean splitting."""
from metrics import *

def held_out():
    curves=[]; summary=[]
    rng=np.random.default_rng(20261217)
    errors=rng.normal(size=(len(real),14))*[bi[n,1][1] for n in range(12,26)]
    for k in K:
        v,c,y,a,X,B,tr,te=bg(get_modes(k,'base'),12,25)
        rad=np.array([i for i,t in enumerate(te) if t[1]==0])
        assert [te[i][0] for i in rad]==list(range(15,24))
        nud,shift,reference=v[rad],c[rad],y[rad]
        np.testing.assert_array_equal(reference,obs[::2,0])
        d_obs=np.diff(reference)
        b=np.diff(nud)-d_obs
        e=np.diff(nud+shift)-d_obs
        # Same noise for all four models and for all differences of the same experiment.
        perturb=errors @ np.linalg.pinv(X).T @ B[rad].T
        dy=cpert[:,::2,0]-reference
        simulated=e+np.diff(perturb-dy,axis=1)
        raw=b-np.diff(dy,axis=1)
        np.testing.assert_allclose(simulated.mean(1),e.mean()+((perturb-dy)[:,-1]-(perturb-dy)[:,0])/8,atol=1.e-11)
        for i in range(8):
            curves.append(dict(star=k,n=i+15,golf=d_obs[i],initial=b[i],corrected=e[i],
                               sigma=simulated[:,i].std(ddof=1)))
        lo,hi=np.percentile(simulated.mean(1),[2.5,97.5])
        summary.append(dict(star=k,dnu_observed=d_obs.mean(),dnu_initial=np.diff(nud).mean(),
                       dnu_corrected=np.diff(nud+shift).mean(),offset=e.mean(),lo=lo,hi=hi,
                       rms_raw=rms(b),rms_corrected=rms(e),better=int(sum(abs(e)<abs(b))),
                       trials=len(raw),win=int(sum(rms(simulated,1)<rms(raw,1)))))
    write('intervalos_corrigidos',curves)
    write('separacao_corrigida',summary)
    print(summary)

def recovery():
    t=read(Q/'same_amplitude.csv')
    keys=['M3','M4','uniform']
    scores=[]; matrix=[]
    for k in keys:
        v=np.sort(t[t['truth']==k],order='i')
        np.testing.assert_array_equal(v['i'],np.arange(200))
        row={j:int(sum(v['winner']==j)) for j in keys}
        assert sum(row.values())==200
        matrix.append(dict(injected=k,**row,accuracy=row[k]/200,edges=int(v['edges'].sum())))
        scores.append((v['winner']==k).astype(float))
    # Resample entire triples, not individual spectra.
    by_seed=np.mean(scores,axis=0)
    rng=np.random.default_rng(17122026)
    rates=by_seed[rng.integers(len(by_seed),size=(20000,len(by_seed)))].mean(axis=1)
    lo,hi=np.percentile(rates,[2.5,97.5])
    write('confusao',matrix)
    write('acerto_conjunto',[dict(accuracy=by_seed.mean(),lo=lo,hi=hi,triples=len(by_seed),
                                 resamples=len(rates),seed=17122026)])
    print(matrix,by_seed.mean(),lo,hi)
if __name__=='__main__':
    held_out()
    recovery()
    finish('Separações corrigidas e discriminação a três perfis',
        'Testar a forma dos intervalos radiais depois de corrigir a superfície e incluir um controlo de desdobramento constante.',
        'Oito diferenças consecutivas para n=15 a 23. Ajuste aos 14 dipolos BiSON. 300 perturbações conjuntas. Comparação de três previsões em 200 triplos com ruído comum. Reamostragem de triplos 20000 vezes, semente 17122026.',
        'Tabelas geradas. A incerteza é condicional ao ajuste e ao ruído simulados. A escolha em espectros sintéticos não é um teste de deteção no Sol.',
        'Separar a capacidade de representar os dados da capacidade de identificar a física.',
        [A/'metrics.py',A/'shape.py',O/'parameters.npz',O/'mc_centres.npy',bifile,
        *sorted((D/'spectra').glob('*/p_normal/freqs_summary.txt')),
        *[Q/(s+'.csv') for s in ['same_amplitude','confusao','acerto_conjunto','intervalos_corrigidos','separacao_corrigida']]])
