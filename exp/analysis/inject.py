"""Parametric recovery test. Noise is generated before masking, in complex bands."""
from golf import *
def simulate(out,B):
    saved=np.load(out/'parameters.npz')
    rng=np.random.default_rng(20261211)
    vals=[]; centres=[]
    for kind in ['null','cut4']:
        true=saved[kind].copy()
        if kind=='cut4':true[-1]=.4
        for i in range(B):
            noise=(rng.normal(size=(K,1464))+1j*rng.normal(size=(K,1464)))/np.sqrt(2)
            y=sample(true,noise)
            a=fit(y,(.14,.47) if kind=='null' else (.4,))
            c,h,g,b,s=unpack(a.x)
            stat=np.nan
            if kind=='null':
                null=fit(y,(0.,),fixed=0)
                stat=max(0,2*(null.fun-a.fun))
            else:centres.append(c)
            vals.append((true[-1],i,s,stat,np.mean(np.diff(c[::2,0])),np.mean(np.diff(c[1::2,0])),np.mean(c[::2,0]-c[::2,1]),(abs(c-ref)>1.999).sum()))
            if i%50==0:print(kind,i,vals[-1],flush=True)
    write(out/'mc.csv','input sample s_uHz LR_null D0 D1 d02 edge',vals)
    np.save(out/'mc_centres.npy',centres)
if __name__=='__main__':simulate(Path(sys.argv[1]),int(sys.argv[2]))
