"""Recreate article panels and the table of radial modes. Run in the Astrolab project."""
from pathlib import Path
import numpy as np
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from scipy.ndimage import gaussian_filter1d
B=Path(__file__).resolve().parent
H=B.parent
out=Path(sys.argv[1])
(out/'figuras').mkdir(parents=True,exist_ok=False)
sys.path.insert(0,str(H))
import golf
navy='#192F48';sea='#007367';rust='#B34520';blue='#4265A4';grey='#637786'
plt.rcParams.update({'font.size':8.35,'axes.spines.top':False,'axes.spines.right':False,
  'axes.spines.left':False,'axes.edgecolor':'#A1B3BD','axes.labelcolor':navy,'text.color':navy,
  'ytick.color':navy,'xtick.color':navy,'xtick.major.size':2,'ytick.major.size':0,
  'axes.grid':True,'axes.grid.axis':'y','grid.color':'#D9E1E7','grid.linewidth':.55,
  'axes.axisbelow':True,'legend.frameon':False,'legend.fontsize':7.6,'legend.handlelength':1.45,
  'legend.handletextpad':.45,'legend.borderaxespad':.1,'legend.columnspacing':.85,
  'axes.titlelocation':'left','axes.titlesize':9.2,'axes.titleweight':'bold',
  'lines.linewidth':1.4,'lines.markersize':4,'pdf.fonttype':42})
def comma(x,_):return f'{x:g}'.replace('.',',').replace('-','−')
def panels(ta,tb,h=2.4):
    f,(a,b)=plt.subplots(1,2,figsize=(7.03,h))
    f.subplots_adjust(left=.085,right=.983,bottom=.22,top=.825,wspace=.31)
    for ax,txt in ((a,ta),(b,tb)):
        ax.set_title(txt,pad=9)
        ax.xaxis.set_major_formatter(FuncFormatter(comma))
        ax.yaxis.set_major_formatter(FuncFormatter(comma))
    return f,a,b
def save(f,name):
    f.savefig(out/'figuras'/(name+'.pdf'),bbox_inches='tight',pad_inches=.045,metadata={'CreationDate':None})
    plt.close(f)
def read(p):return np.genfromtxt(p,delimiter=',',names=True,dtype=None,encoding='utf8')
t=read(H/'study/acoustic/centres.csv')
def col(m,tag='raw',k='model'):return t[(t['name']==m)&(t['method']==tag)][k]
g=col('M1',k='golf')
n=np.arange(15,24)
mc=np.load(H/'observations/mc_centres.npy')[:,::2,0]
sig=mc.std(0,ddof=1); sigd=np.diff(mc,axis=1).std(0,ddof=1)
assert abs(np.std((mc[:,-1]-mc[:,0])/8,ddof=1)-.01491960595902838)<1e-10
circ=np.genfromtxt(H/'controls/circular/freqs_summary.txt',names=True,skip_header=5)
c=np.array([circ['Refreq'][(circ['l']==0)&(circ['n_pg']==j)].item() for j in n])
e=col('M1');a3=col('M2')
with open(out/'modos.tex','w') as stream:
    for i in range(9):
        vals=[g[i],sig[i],e[i],a3[i],e[i]-g[i]]
        vals+= [np.diff(g)[i],sigd[i],np.diff(e)[i]] if i<8 else [None]*3
        print(str(15+i)+' & '+' & '.join(('$'+f'{u:.3f}'.replace('.','{,}')+'$') if u is not None else '---' for u in vals)+r'\\',file=stream)
p=read(H/'study/acoustic/profile.csv')
f,a,b=panels('a   Desvio da velocidade do som','b   Tempo de viagem desde o centro')
a.axhline(0,color=grey,lw=.7)
a.axvspan(.65,.75,color='#EBEFF1')
for key,label,colour,s in [('M1','GS98',sea,'o'),('M2','AGSS09',rust,'^')]:
    u=p[p['name']==key]
    a.plot(u['r'],100*u['residual'],s+'-',color=colour,ms=2.8,lw=1.05,label=label)
a.set(xlabel='Raio fracionário, r/R',ylabel='(Basu − modelo) / modelo (%)',xlim=(0,1),ylim=(-.61,1.24))
a.legend(loc='upper left')
z=np.loadtxt(H/'models/M1/solar.mesa',skiprows=1)
R=float((H/'models/M1/solar.mesa').open().readline().split()[2])
x=z[:,1]/R
v=np.sqrt(z[:,9]*z[:,4]/z[:,6])
time=np.r_[0,np.cumsum(.5*np.diff(z[:,1])*(1/v[:-1]+1/v[1:]))]
tp=np.interp(1,x,time)
print('travel',tp,np.interp(.99,x,time),time[-1])
b.plot(x,time,color=sea)
b.axvline(.99,color=rust,ls=':',lw=1)
b.plot([.99,1],[np.interp(.99,x,time),tp],'o',c=rust,ms=3.5)
b.annotate('Último 1% do raio\n≈ 423 s',(.99,3190),(.24,2750),arrowprops={'arrowstyle':'->','color':rust,'lw':.8},color=rust)
b.set(xlabel='Raio fracionário, r/R',ylabel='Tempo acumulado (s)',xlim=(0,1.035),ylim=(0,3900))
save(f,'estrutura')
f,a,b=panels('a   Dispersão diária da velocidade','b   Oscilações no espectro do GOLF',2.24)
days=read(H/'observations/days.csv')
for j,(name,co) in enumerate(zip(['C1–PM1','C1–PM2','C2–PM1','C2–PM2'],[blue,sea,rust,'#8C719D'])):
    u=days[days['id']==j]
    a.plot(u['day'],u['std'],lw=.72,c=co,label=name)
a.axvspan(153,157,color='#9CABBA',alpha=.38)
a.set(xlim=(0,183),xlabel='Dias desde 11 de abril de 1996',ylabel='Desvio padrão (unid. do ficheiro)')
a.legend(loc='upper left',ncol=2,fontsize=7.1)
a.set_ylim(0,1.48*days['std'].max())
power=golf.power(golf.read()[1],(golf.sep*golf.D,(golf.sep+4)*golf.D))
k=(golf.F<5000);sm=gaussian_filter1d(power,2/golf.df)
b.plot(golf.F[k][::7]/1000,sm[k][::7]/max(sm[(golf.F>2000)&(golf.F<4000)]),c=navy,lw=.67)
b.axvspan(g[0]/1000,g[-1]/1000,color=sea,alpha=.10)
b.set(xlim=(0,5),xlabel='Frequência (mHz)',ylabel='Potência relativa',yscale='log',ylim=(.00025,5))
b.set_yticks([.001,.01,.1,1],['0,001','0,01','0,1','1'])
save(f,'golf')
f,a=plt.subplots(figsize=(3.36,1.66))
par=np.load(H/'observations/primary.npz');i=10
y=power[golf.idx[i]];mu=golf.model(par['x'])[i]*par['scale'][i,0]
a.plot(golf.freq[i],y/np.max(mu),lw=.52,c='#8FA8BC')
a.plot(golf.freq[i],mu/np.max(mu),color=rust,lw=1.28)
a.set(xlim=(2885,2903),xlabel='Frequência (μHz)',ylabel='Potência relativa')
a.set_xticks([2886,2890,2894,2898,2902])
a.ticklabel_format(useOffset=False,axis='x')
for nu,lab in [(2889.55,'ℓ = 2'),(2898.82,'ℓ = 0')]:
    a.text(nu,1.01*max(y)/max(mu),lab,ha='center',color=navy)
a.set_ylim(0,1.2*max(y)/max(mu))
save(f,'ajuste')
f,a,b=panels('a   Erro de cada frequência radial','b   Separações entre modos vizinhos')
a.axhline(0,c=grey,lw=.75)
for arr,lab,co,mk in [(e,'M1',sea,'o'),(c,'Controlo',rust,'s')]:
    a.plot(n,arr-g,mk+'-',label=lab,color=co)
    b.plot(n[:-1],np.diff(arr),mk+'-',label=lab,color=co)
a.set(xticks=n,xlabel='Ordem radial, n',ylabel='Modelo − GOLF (μHz)',ylim=(-15.2,7.2))
a.legend(ncol=2,loc='center left')
b.errorbar(n[:-1],np.diff(g),yerr=sigd,fmt='D-',label='GOLF',color=navy,ms=3,capsize=2,lw=1)
b.set(xticks=n[:-1],xlabel='Ordem inferior do intervalo, n',ylabel='Grande separação (μHz)',ylim=(132.7,136.2))
b.legend(loc='upper left')
save(f,'controlo')
f,a,b=panels('a   Previsão adiabática','b   Após transferência do BiSON')
for ax,tag in [(a,'raw'),(b,'BG12_25')]:
    ax.axhline(0,c=grey,lw=.75)
    for model,label,co,mk in [('M1','GS98',sea,'o'),('M2','AGSS09',rust,'^')]:
        ax.errorbar(n,col(model,tag)-g,yerr=sig,label=label,fmt=mk+'-',color=co,ms=3.6,capsize=1.8,lw=1.18)
    ax.set(xticks=n,xlabel='Ordem radial, n',ylabel='Modelo − GOLF (μHz)')
    ax.legend(loc='upper left',ncol=2)
a.set_ylim(-3.75,6.6);b.set_ylim(-1.65,1.52)
save(f,'superficie')


# Compare measurements and predictions without wrapping modulo at the left edge.
fit=golf.unpack(par['x'])[0]
data=np.genfromtxt(H/'models/M1/freqs_summary.txt',names=True,skip_header=5)
f,a,b=panels('a   Frequências calculadas em M1','b   Diagrama échelle do GOLF',2.45)
for l,color,marker in [(0,sea,'o'),(1,rust,'^'),(2,blue,'s'),(3,'#846398','D')]:
    pred=data['Refreq'][data['l']==l]
    v=fit[l%2::2,l//2]
    a.scatter(np.full_like(pred,l),pred/1000,s=9,color=color,marker=marker)
    b.scatter((v+16)%134.305-16,v/1000,s=13,color=color,marker=marker,label='ℓ = '+str(l))
a.set(xticks=range(4),xlim=(-.5,3.5),xlabel='Grau angular, ℓ',ylabel='Frequência (mHz)')
b.set(xlabel='Frequência reduzida (μHz)',ylabel='Frequência (mHz)',xlim=(-16,119),ylim=(2.12,3.66))
b.legend(ncol=4,loc='upper center',fontsize=6.9,columnspacing=.45,handletextpad=.1)
save(f,'echelle')
f,a,b=panels('a   Rotação no interior solar','b   Desdobramento por unidade de m',2.55)
for key,color,mk in [('M3',rust,'^'),('M4',sea,'o')]:
    path=H/'models'/key
    prof=np.genfromtxt(path/'solar.profile',names=True,skip_header=5)
    hist=np.genfromtxt(path/'LOGS/history.data',names=True,skip_header=5)
    a.plot(prof['radius']/10**hist['log_R'][-1],prof['omega']*1e9/(2*np.pi),color=color,label=key)
    modes=np.genfromtxt(path/'freqs_summary.txt',names=True,skip_header=5)
    z=[row for row in modes if row['l']>0 and 15<=row['n_pg']+(row['l']>=2)<=23]
    b.scatter([row['Refreq']/1000 for row in z],[row['dfreq_rot']*1000-1e9/(365.25*86400) for row in z],color=color,s=12,marker=mk,label=key)
a.set(xlim=(0,1),xlabel='Raio fracionário, r/R',ylabel='Ω / 2π sideral (nHz)')
a.axvspan(.25,.65,color=grey,alpha=.09)
a.axhline(430,color=navy,ls=':',lw=.8)
a.legend(loc='upper right',ncol=2)
b.axhline(395.356,color=navy,ls='--',lw=1,label='GOLF')
b.set(ylim=(355,675),xlabel='Frequência (mHz)',ylabel='Desdobramento sinódico (nHz)')
b.legend(loc='upper center',ncol=3)
save(f,'rotacao')
f,a,b=panels('a   Evolução até à idade solar','b   Composição à idade solar',2.45)
for name,co,sty in [('M1',sea,'-'),('M2',rust,'--')]:
    path=H/'models'/name
    history=np.genfromtxt(path/'LOGS/history.data',names=True,skip_header=5)
    prof=np.genfromtxt(path/'solar.profile',names=True,skip_header=5)
    a.plot(10**history['log_Teff'],history['log_L'],sty,color=co,label=name)
    r=prof['radius']/10**history['log_R'][-1]
    b.plot(r,prof['x_mass_fraction_H'],sty,color=co,label=name)
    b.plot(r,prof['y_mass_fraction_He'],sty,color=co)
a.plot(5772,0,'*',color=navy,markersize=9,label='Sol')
a.invert_xaxis()
a.set(xlabel='Temperatura efetiva (K)',ylabel='log₁₀ (L / L solar)')
a.legend(loc='best')
b.set(xlabel='Raio fracionário, r/R',ylabel='Fração em massa',ylim=(.15,.85),xlim=(0,1))
b.text(.82,.77,'H',color=navy)
b.text(.82,.30,'He',color=navy)
b.legend(loc='center right')
save(f,'evolucao')
