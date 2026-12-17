"""Refit 18 pairs for model-specific rotational offsets with and without a free scale."""
from common import *
from scipy.optimize import minimize
from scipy import fft
import time
from concurrent.futures import ThreadPoolExecutor

par=np.load(O/'parameters.npz')
x=par['cut4']
y0=np.load(O/'primary.npz')['y']
m,w=g.VIS
slot=[0,0,1,1,1,1]
nonrad=np.array([[i[1]!=0 for i in pair] for pair in g.pairs])
bounds=[(-2,2)]*2+[(-5,11)]*2+[(np.log(.12),np.log(4)),(-5,3)]
def objective(v,y,template,single,free):
    scale=v[-1] if free else 1.
    p=(v[:-1] if free else v).reshape(g.K,-1)
    centre=g.ref+p[:,:2]
    amp=np.exp(p[:,2:4])
    bg=np.exp(p[:,5,None])
    width=np.exp(p[:,[4,4 if single else 6]])[:,slot,None]
    d=(g.freq[:,None,:]-centre[:,slot,None]-(scale*template-orbit)[:,slot,None]*m)*2/width
    lor=1/(1+d*d)
    signal=amp[:,slot,None]*w*lor
    mu=bg+signal.sum(1)
    u=y/mu
    z=(1-u)/mu
    def inner(t):return np.einsum('ij,ikj->ik',z,t)
    def pair(t):return np.column_stack((t[:,:2].sum(1),t[:,2:].sum(1)))
    dc=inner(4*signal*d*lor/width)
    dw=pair(inner(2*signal*(1-lor)))
    J=np.column_stack((pair(dc),pair(inner(signal)),dw.sum(1) if single else dw[:,0],(z*bg).sum(1)))
    if not single:J=np.column_stack((J,dw[:,1]))
    jac=J.ravel()
    if free:jac=np.r_[jac,np.sum(dc*m[:,:,0]*template[:,slot])]
    return (np.log(mu)+u).sum(),jac
def fit(y,t,single=True,free=False,fast=False):
    stages=[x] if fast else [x,par['null']]
    runs=[]
    for start in stages:
        u=start[:-1].reshape(g.K,6).copy()
        if not single:u=np.column_stack((u,u[:,4]))
        b=(bounds if single else bounds+[bounds[4]])*g.K
        v=u.ravel()
        if free:
            v=np.r_[v, (.43 if start is x else .25)/t[nonrad].mean()]
            b=b+[(0.10,1.9)]
        if not fast and start is x:
            step=np.sin(np.arange(v.size))*1e-6
            loss,jac=objective(v,y,t,single,free)
            df=(objective(v+step,y,t,single,free)[0]-objective(v-step,y,t,single,free)[0])/2
            np.testing.assert_allclose(df,jac@step,rtol=1.e-4,atol=1.e-7)
        a=minimize(objective,v,args=(y,t,single,free),jac=True,method='L-BFGS-B',bounds=b,options={'maxiter':700,'ftol':1.e-11,'maxls':45})
        if a.success:runs.append(a)
    if not runs and fast:return fit(y,t,single,free,False)
    best=min(runs,key=lambda a:a.fun)
    mul=best.x[-1] if free else 1.
    p=(best.x[:-1] if free else best.x).reshape(g.K,-1)
    return dict(nll=best.fun,scale=mul,synodic_nHz=1000*(mul*t[nonrad].mean()-orbit),edge=int(np.sum(abs(p[:,:2])>1.999)))
def sample(t,noise):
    grid=(g.mid[:,None]+np.arange(-732,732))*g.df
    signal=g.model(np.r_[x[:-1],1.],f=grid,vis=(m*(t-orbit)[:,slot,None],w))
    y=fft.ifft(noise*np.sqrt(signal),axis=1)
    y[:,g.sep*8:(g.sep+4)*8]=0
    return abs(fft.fft(y,axis=1)[:,732-285:732+286])**2*183/179
def recover(i):
    rng=np.random.default_rng(2026121700+i)
    noise=(rng.normal(size=(18,1464))+1j*rng.normal(size=(18,1464)))/np.sqrt(2)
    result=[]
    for key in ['M3','M4']:
        y=sample(tmpl[key],noise)
        for free in [False,True]:
            a,b=[fit(y,tmpl[k],free=free,fast=True) for k in ('M3','M4')]
            result.append(dict(truth=key,i=i,free=int(free),cost3=a['nll'],cost4=b['nll'],delta=a['nll']-b['nll'],edge=a['edge']+b['edge'],scale3=a['scale'],scale4=b['scale']))
    return result
def analyze(kind):
    global tmpl
    tmpl={k:fields(modes(source(k,kind)),'dfreq_rot') for k in ['M3','M4']}
    tmpl['const']=np.full((g.K,2),.397+orbit)
    if kind=='base':
        # The constant model with 397 nHz should reproduce the original likelihood exactly.
        np.testing.assert_allclose(objective(x[:-1],y0,tmpl['const'],True,False)[0],g.loss(np.r_[x[:-1],.397],y0)[0])
    rows=[]
    for i,series in enumerate(g.read()):
        for mask,gap in [('cut4',(153*g.D,157*g.D)),('all',None)]:
            if kind!='base' and (i!=1 or not gap):continue
            y=g.power(series,gap)[g.idx]; y/=np.median(y,axis=1)[:,None]
            if i==1 and gap:np.testing.assert_allclose(y0,y)
            for single in [True,False]:
                for free in [False,True]:
                    for name,t in tmpl.items():
                        row=fit(y,t,single,free)
                        if i==1 and gap and name=='const' and single and free:
                            np.testing.assert_allclose(row['nll'],g.loss(x,y0)[0],atol=2e-5,rtol=0)
                        rows.append(dict(channel=i,mask=mask,single=int(single),free=int(free),template=name,**row))
    write('rotation_'+kind,rows)
    print(kind,[row for row in rows if row['channel']==1 and row['mask']=='cut4' and row['single']],flush=True)
    if kind=='base':
        recovered=[]
        with ThreadPoolExecutor(2) as pool:
            for i,res in enumerate(pool.map(recover,range(100))):
                recovered+=res
                if i%10==9:print('paired recoveries',i+1,flush=True)
        write('injections',recovered)
        for truth in ['M3','M4']:
            for free in [0,1]:
                sub=[r for r in recovered if r['truth']==truth and r['free']==free]
                print(truth,free,sum((r['delta']>0)==(truth=='M4') for r in sub),sum(r['edge'] for r in sub),flush=True)
    finish('Desdobramento com amplitude livre · '+kind,'Distinguir a taxa média da forma prevista por M3 e M4.',
        'Otimização do espectro em 18 pares e 27 modos não radiais com componentes fixas ou fator de escala sideral positivo. Na referência, 100 pares de injeções com a mesma realização de ruído por par, máscara de quatro dias, 2 hipóteses por perfil.',
        'Ajustes terminados. Os testes de recuperação são condicionais ao modelo simétrico de picos. Não equivalem a observações independentes.',
        'A comparação física com parâmetros fixos é distinta de ajustar posteriormente a amplitude.',[source(k,kind)/'freqs_summary.txt' for k in ['M3','M4']]+[O/'parameters.npz',O/'primary.npz',Q/('rotation_'+kind+'.csv')]+([Q/'injections.csv'] if kind=='base' else []))
if __name__=='__main__':
    for kind in sys.argv[2:]:
        deadline=time.monotonic()+7200
        while not all((source(k,kind)/'freqs_summary.txt').exists() and len((source(k,kind)/'freqs_summary.txt').read_text().splitlines())>=122 for k in ['M3','M4']):
            if time.monotonic()>deadline: raise TimeoutError(kind)
            time.sleep(20)
        analyze(kind)
