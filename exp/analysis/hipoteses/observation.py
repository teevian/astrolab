from common import *
from scipy.optimize import minimize
from scipy.signal import correlate
from scipy.ndimage import gaussian_filter1d
from rotation import objective,bounds,y0
t=np.load(O/'parameters.npz')
c=g.unpack(t['cut4'])[0]
a=g.unpack(t['all'])[0]
mc=np.load(O/'mc_centres.npy')
assert mc.shape==(300,18,2)
controls=[]
for name in t.files:
    b=g.unpack(t[name])[0]
    other=name.replace('cut4','all') if name.startswith('cut4') else 'all'
    u=g.unpack(t[other])[0]
    controls.append(dict(name=name,reference=other,rms_nHz=1000*rms(b-u),max_nHz=1000*np.max(abs(b-u)),
                         s_nHz=t[name][-1]*1000,ds_nHz=(t[name][-1]-t[other][-1])*1000,
                         dnu=np.diff(b[::2,0]).mean(),dnu_low=np.diff(b[:9:2,0]).mean(),dnu_high=np.diff(b[8::2,0]).mean()))
write('mascaras',controls)
cuts=[z for z in controls if z['name'].startswith('control')]
assert len(cuts)==43
print('controls',len(cuts),np.min([z['rms_nHz'] for z in cuts]),np.median([z['rms_nHz'] for z in cuts]))
z=np.diff(mc[:,::2,0],axis=1)
corr=np.corrcoef(z,rowvar=False)
var=np.cov(z,rowvar=False)
np.testing.assert_allclose(z.mean(1).var(ddof=1),var.sum()/64)
np.savetxt(Q/'covariance.csv',var,delimiter=',')
np.savetxt(Q/'correlation.csv',corr,delimiter=',')
dnu=np.diff(c[::2,0])
print('std',np.sqrt(var.sum())/8,np.sqrt(var.trace())/8,np.diag(corr,1))
write('intervalos',[dict(n=j+15,dnu=v,sigma=z[:,j].std(ddof=1)) for j,v in enumerate(dnu)])
power=g.power(g.read()[1],(g.sep*g.D,(g.sep+4)*g.D))
sel=(g.F>=2000)&(g.F<=3500)
acfs=[]
for sigma in [0.5,1,2]:
    y=gaussian_filter1d(power[sel],sigma/g.df)
    y=y-y.mean()
    ac=correlate(y,y,method='fft')[len(y)-1:]; ac/=ac[0]
    lag=np.arange(len(ac))*g.df
    for low,high in [(50,85),(105,165),(240,295)]:
        k=np.where((lag>=low)&(lag<=high))[0];i=k[ac[k].argmax()]
        acfs.append(dict(sigma=sigma,window=low,lag=lag[i],height=ac[i]))
    if sigma==1:np.savetxt(Q/'acf.csv',np.c_[lag[lag<=300],ac[lag<=300]],delimiter=',',header='lag_uHz,ACF',comments='')
write('picos_acf',acfs)
def shared(separate,null):
    templ=np.full((g.K,2),1.0)
    out=[]
    for seed in ['cut4','null']:
        raw=t[seed][:-1].reshape(g.K,6)
        if separate:raw=np.c_[raw,raw[:,4]]
        x=np.r_[raw.ravel(),t[seed][-1]+orbit]
        b=(bounds+[bounds[4]]*int(separate))*g.K+[(orbit,orbit if null else .85+orbit)]
        res=minimize(objective,x,args=(y0,templ,not separate,True),jac=True,method='L-BFGS-B',bounds=b,options={'ftol':1.e-12,'maxiter':800})
        if res.success:out.append(res)
    a=min(out,key=lambda r:r.fun)
    return dict(separate=int(separate),null=int(null),nll=a.fun,split_nHz=(a.x[-1]-orbit)*1000)
widths=[shared(b,n) for b in [False,True] for n in [False,True]]
print(widths,flush=True)
write('larguras',widths)
degree_index=np.array([[0,0,1,1,1,1],[0,0,2,2,2,2]]*9)
m,w=g.VIS
def obj(x,y):
    vis=m*x[-3:][degree_index][:,:,None],w
    u=np.r_[x[:-3],1.]
    a,j=g.loss(u,y,vis=vis)
    mu,dc,*_=g.model(u,vis=vis,grad=True)
    grad=np.sum(((1-y/mu)/mu)[:,None,:]*dc*m,axis=2)
    return a,np.r_[j[:-1],np.bincount(degree_index.ravel(),weights=grad.ravel())]
x=t['cut4'].copy()
b=bounds*g.K+[(0,.85)]*3
def solve(y,starts):
    fits=[minimize(obj,np.r_[x[:-1],[s]*3],args=(y,),jac=True,bounds=b,method='L-BFGS-B',options={'maxiter':900,'ftol':1.e-11}) for s in starts]
    v=min((a for a in fits if a.success),key=lambda a:a.fun)
    s=v.x[-3:]*1000
    return dict(nll=v.fun,l1=s[0],l2=s[1],l3=s[2],span=np.ptp(s))
degrees=[dict(index=-1,**solve(y0,[.2,.4,.6]))]
x[-1]=.4
rng=np.random.default_rng(411)
for i in range(150):
    noise=(rng.normal(size=(18,1464))+1j*rng.normal(size=(18,1464)))/np.sqrt(2)
    sim=g.sample(x,noise)
    try:out=solve(sim,[.4])
    except ValueError:out=solve(sim,[.25,.5])
    degrees.append(dict(index=i,**out))
write('graus',degrees)
print('degrees',degrees[0],sum(d['span']>=degrees[0]['span'] for d in degrees[1:]))
finish('GOLF · autocorrelação, exclusões, larguras e graus','Testar a robustez das medições e da identificação da rotação.',
       'GOLF C1–PM2, catálogos novos. FFT, 43 cortes, covariância de 300 recuperações, autocorrelação 2–3,5 mHz; 150 simulações com taxa única de 400 nHz.',
       'Testes terminados. As ordenadas de potência são correlacionadas pela janela e as contagens condicionais ao modelo de picos.',
       'Separar seleção de canal, medição dos centros, erro estatístico e sensibilidade às larguras.',
       [A/'rotation.py',E/'analysis/golf.py',*sorted(O.iterdir()),*sorted(g.DATA.glob('*.dat'))]+[Q/(name+'.csv') for name in ['mascaras','correlation','covariance','intervalos','acf','picos_acf','larguras','graus']])

