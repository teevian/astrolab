"""One panel for the law, one for the independent activity proxy."""
from pathlib import Path
import numpy as np
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
D=Path(sys.argv[1])
def read(p):return np.genfromtxt(p,delimiter=',',names=True,dtype=None,encoding='utf-8')
f=read(D/'f107.csv'); scores=read(Path(sys.argv[2])/'fits.csv')
scores=scores[(scores['run']=='base')&(scores['band']=='wide')&(scores['epoch']=='quiet')]
models=read(Path(sys.argv[2])/'models.csv')
ink='#182F44';green='#006F63';red='#BF4B1B'
plt.rcParams.update({'font.size':8.6,'text.color':ink,'axes.labelcolor':ink,'axes.edgecolor':ink,
 'xtick.color':ink,'ytick.color':ink,'axes.spines.top':False,'axes.spines.right':False,
 'axes.linewidth':.6,'pdf.fonttype':42,'font.family':'DejaVu Sans'})
fig,(a,b)=plt.subplots(1,2,figsize=(7,2.14),gridspec_kw={'width_ratios':[1,1.26]})
fig.subplots_adjust(left=.151,right=.98,bottom=.22,top=.81,wspace=.36)
a.set_title('a   Erro nos 27 modos GOLF',loc='left',size=9.2,weight='bold',pad=10)
b.set_title('b   Atividade em 1996',loc='left',size=9.2,weight='bold',pad=10)
for j,(k,c,mark) in enumerate([('M1',green,'o'),('M2',red,'^')]):
    x=[models[(models['model']==k)&(models['run']=='base')]['raw27'][0]]+list(scores[scores['model']==k]['rms27'])
    a.scatter(x,np.arange(4)[::-1]+.085*(1-2*j),marker=mark,color=c,s=23,label=k,zorder=3)
a.set_yticks(range(4),['Potência 4,9','Cúbica','Dois termos','Sem correção'])
a.set_xlim(0,3);a.set_ylim(-.45,3.54);a.set_xlabel('RMS (µHz)',labelpad=2)
a.set_xticks(range(4));a.grid(axis='y',color='#d8e2e8',lw=.6)
a.legend(loc='upper left',ncol=2,frameon=False,borderpad=.22,handlelength=1,handletextpad=.2,columnspacing=.6,fontsize=8)
x=np.arange(183);y=f['adjusted_sfu']
b.axvspan(152.5,156.5,color='#CBD5DB')
b.plot(x,y,color=ink,lw=.85);b.axhline(y[np.abs(x-154.5)>2].mean(),lw=1,ls='--',color=red)
b.axhline(64,lw=1,color=green)
b.set_xlim(0,182);b.set_ylabel('Fluxo a 10,7 cm (sfu)');b.set_xticks([0,40,81,122,163],['11 abr','21 mai','1 jul','11 ago','21 set'])
b.set_ylim(62,max(y)+2)
b.text(180,64.7,'Sol calmo',color=green,ha='right',size=7.6,backgroundcolor='white')
b.text(0.98,.93,'Média de 72,0 sfu',ha='right',va='top',color=red,size=8,transform=b.transAxes)
fig.savefig(sys.argv[3])
