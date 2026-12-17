from metrics import *
from scipy.linalg import lstsq
rng=np.random.default_rng(20261217)
nbi=rng.normal(size=(300,14))*[bi[i,1][1] for i in range(12,26)]
for name,lo,hi in [('long',12,25),('short',14,23)]:
    for k in K[:2]:
        v,shift,y,coeff,X,B,tr,test=bg(get_modes(k,'base'),lo,hi)
        s=[]
        for i in range(300):
            rhs=nbi[i,lo-12:hi-11]
            c=lstsq(X,rhs,lapack_driver='gelsy')[0]
            s.append(rms(v+shift-y+np.einsum('ij,j->i',B,c)-(cpert[i]-obs).ravel()[[keys.index(t) for t in test]]))
        r=read(Q/'repeticoes.csv')
        np.testing.assert_allclose(s,r[k][r['test']==name],atol=1.e-10,rtol=0)
        z=read(Q/'projecao.csv');z=z[z['basis']==k]
        pred=np.einsum('ij,j->i',B,lstsq(B,z['difference'],lapack_driver='gelsy')[0])
        np.testing.assert_allclose(pred,z['smooth'],atol=1.e-10,rtol=0)
print('QR verified')
