"""Paired propagation of GOLF errors and quoted BiSON mode errors. No reuse of archived model tables."""
from metrics import *
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(20261217)
z={k:get_modes(k,'base') for k in K}
cases=['full','short']
probes=[];stats=[];records=[];profiles=[]
# Nonparametric use of Monte Carlo errors centred to the observed catalogue.
B=len(real)
bidx=[(n,1) for n in range(12,26)]
noise_b=rng.normal(size=(B,len(bidx)))*[bi[i][1] for i in bidx]
noise_g=(cpert-obs).reshape(B,-1)
def q3(x):
    return [float(v) for v in np.percentile(x,[2.5,50,97.5])]
def add(label,point,x,y):
    lo,med,hi=q3(x-y)
    stats.append(dict(test=label,difference=point,low=lo,median=med,high=hi,first_smaller=int(sum(x<y)),count=len(x)))
    for i,(l,r) in enumerate(zip(x,y)):records.append(dict(test=label,rep=i,M1=l,M2=r))
for trainband,start,stop in [('long',12,25),('short',14,23)]:
    corrected={};est={};raw={};obsErr={};design={}
    for k in K:
        t,shift,y,coeff,X,Btest,train,test=bg(z[k],start,stop)
        design[k]=Btest
        obsErr[k]=t+shift-y
        result=rms(obsErr[k])
        cols=[keys.index(i) for i in test]
        nbi=noise_b[:,[bidx.index(i) for i in train]]
        moves=nbi@np.linalg.pinv(X).T@Btest.T
        corrected[k]=rms(obsErr[k]+moves-noise_g[:,cols],1)
        raw[k]=rms(t-y-noise_g[:,cols],1)
        np.testing.assert_allclose(X@coeff,X@np.linalg.pinv(X)@np.array([bi[i][0]-z[k][i]['Refreq'] for i in train]),atol=1.e-10)
        est[k]=(result,rms(t-y))
        for j in range(len(train)):
            a=np.delete(X,j,0);b=np.delete([bi[i][0]-z[k][i]['Refreq'] for i in train],j)
            diff=t+Btest@np.linalg.lstsq(a,b,rcond=None)[0]-y
            probes.append(dict(kind='train',band=trainband,star=k,order=train[j][0],rms=rms(diff)))
        for n in range(15,24):
            keep=[j for j,(nn,ll) in enumerate(test) if nn+int(ll>=2)!=n]
            probes.append(dict(kind='observed',band=trainband,star=k,order=n,rms=rms(obsErr[k][keep])))
    add(trainband,est['M1'][0]-est['M2'][0],corrected['M1'],corrected['M2'])
    if trainband=='long':
        add('raw',est['M1'][1]-est['M2'][1],raw['M1'],raw['M2'])
        print('transfer',est)
# Cross-model decomposition. The projection is a descriptive diagnostic, not validation.
for k in K[:2]:
    delta=np.array([z['M1'][i]['Refreq']-z['M2'][i]['Refreq'] for i in test])
    P=design[k]@np.linalg.pinv(design[k])
    pred=P@delta
    np.testing.assert_allclose(P@P,P,atol=1.e-10)
    for i,v,a in zip(test,delta,pred):
        profiles.append(dict(basis=k,n=i[0],l=i[1],difference=v,smooth=a,remaining=v-a))
    print('projection',k,rms(delta),rms(delta-pred),1-rms(delta-pred)**2/rms(delta)**2)
def vector_ratios(cat,k):
    di=diagnostics(cat,range(16,23))
    return np.array([fun(di[:,kind])-di[:,j] for fun,j,kind in zip(funcs[k],[4,5,6],[0,0,1])])
funcs={k:ratios(z[k]) for k in K[:2]}
dobs={k:vector_ratios(data,k) for k in K[:2]}
dr={k:np.stack([vector_ratios(dict(zip(keys,u.flat)),k) for u in cpert]) for k in K[:2]}
for j,label in enumerate(['r02','r01','r10']):
    add(label,rms(dobs['M1'][j])-rms(dobs['M2'][j]),rms(dr['M1'][:,j,:],1),rms(dr['M2'][:,j,:],1))
    for k in K[:2]:
        for i in range(7):
            probes.append(dict(kind=label,band='common',star=k,order=16+i,rms=rms(np.delete(dobs[k][j],i))))
write('projecao',profiles);write('incertezas',stats);write('repeticoes',records);write('omissoes',probes)
print(stats)
# Exact radial separation from extrema vs sub-band or linear estimators on the same nine centres.
rows=[]
for k,v in [('GOLF',obs),*[(k,fields(z[k])) for k in K]]:
    for l in range(4):
        a=get_series(v,l)
        rows.append(dict(star=k,l=l,low=(a[4]-a[0])/4,high=(a[-1]-a[4])/4,full=(a[-1]-a[0])/8,linear=np.polyfit(np.arange(9),a,1)[0],scatter=np.std(np.diff(a),ddof=1)))
write('bandas',rows)
# Sensitivity calculation on M1 only. Contrast the SAME star between two prescribed rotations.
rows=[]
for kind in ['p','g']:
    base,step=[modes(D/'spectra/M1'/(kind+'_'+key)) for key in ['rigid','inner']]
    for n in (range(15,24) if kind=='p' else range(-25,-14)):
        u,v=base[n,1],step[n,1]
        assert abs(u['Refreq']-v['Refreq'])<1.e-7
        np.testing.assert_allclose(u['dfreq_rot'],.430*u['beta'],rtol=1e-8)
        rows.append(dict(kind=kind,n=n,nu=u['Refreq'],beta=u['beta'],rigid_nHz=1000*u['dfreq_rot'],step_nHz=1000*v['dfreq_rot'],change_nHz=1000*(v['dfreq_rot']-u['dfreq_rot']),weight=100*(v['dfreq_rot']/u['dfreq_rot']-1)))
write('nucleo',rows)
print('core',[(j,np.mean([r['change_nHz'] for r in rows if r['kind']==j])) for j in ['p','g']])
finish('Transferência entre graus e resposta do núcleo em M1','Quantificar a sensibilidade aos picos individuais e ao núcleo em estruturas recalculadas.',
'300 vetores centrados de erros GOLF com ruído BiSON gaussiano por dipolo, bandas 12–25 e 14–23, omissão de ordens e projeção em duas funções de superfície. Em M1, duplicar a rotação apenas em r/R < 0,08.',
'Testes efetuados. A simulação ignora a covariância BiSON não fornecida e erros de modelação. A projeção descreve a forma de uma diferença, sem a localizar.',
'Caderno por hipótese. Manter a distinção entre precisão condicional, teste nos graus reservados e previsão de modos g.',
[A/'metrics.py',O/'mc_centres.npy',O/'parameters.npz',bifile]+sorted((D/'spectra').glob('*/*/freqs_summary.txt'))+[Q/(s+'.csv') for s in ['projecao','incertezas','repeticoes','omissoes','bandas','nucleo']])

