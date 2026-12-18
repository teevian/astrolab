from scipy.ndimage import gaussian_filter1d
from book import *
A1='GOLF · 183 dias'
audit=source_table('audit')
a,b=plot(6,'a   Dispersão ao longo dos 183 dias','b   Fundo lento / banda acústica')
days=source_table('days')
channels=['C1–PM1','C1–PM2','C2–PM1','C2–PM2']
for i,color in enumerate([blue,green,red,violet]):
    v=days[days['id']==i]
    a.plot(v['day'],v['std'],c=color,label=channels[i],lw=.95)
a.legend(ncol=2,loc='upper left',fontsize=7.6);a.set_ylim(0,days['std'].max()*1.42)
a.set(xlabel='Dias desde 11 de abril',ylabel='Desvio padrão (unid. nativas)')
bar(b,channels,audit['slow_to_p'],[blue,green,red,violet],True);b.set_xlabel('Razão de potências médias')
page(6,A1,'Qual das quatro séries escolher?',
'Se as calibrações retirarem igualmente bem as variações lentas, o fundo relativo ao sinal acústico deverá ser semelhante nos quatro ficheiros.',
r'O instrumento GOLF, a bordo do SOHO, mede a velocidade ao longo da linha de visão integrada no disco solar, a partir das riscas do sódio. Duas calibrações transformam as intensidades de dois fotomultiplicadores em quatro séries. A granulação e as variações instrumentais lentas podem contribuir para a potência perto da origem. Retirar a média elimina apenas a componente constante.',
r'Lemos 790\,560 pontos por série, espaçados de 20 s, de 11 de abril a 10 de outubro de 1996. Para cada série completa subtraímos a média e calculámos o espectro de potência unilateral. Verificámos a igualdade de Parseval e dividimos a potência média entre 0 e 500~\uHz{} pela média entre 2500 e 3500~\uHz{}. O uso de médias evita confundir largura da banda com nível de potência.',
tab(['Indicador',*channels],[['Fundo / sinal',*[fmt(v) for v in audit['slow_to_p']]],['Sinal / 6–8 mHz',*[fmt(v,2) for v in audit['p_to_high']]],['Amostras nulas',*[str(v) for v in audit['zeros']]]]),
r'A menor razão de fundo corresponde a C1–PM2, que adotámos para o estudo. A vantagem sobre C1–PM1 é pequena. Se o critério fosse o contraste com a banda acima de 6 mHz, a ordenação seria diferente. As quatro séries partilham a realização do Sol e não quadruplicam a duração da observação.',
'GOLF, documentação da série e Gabriel et al. (1997) · audit.csv e days.csv')
common=source_table('common')
a,b=plot(7,'a   Correlação entre detetores','b   Potência acústica relativa')
rr=[]
for i,col in enumerate([green,red],1):
    v=common[common['cal']==i]
    ref=~np.isin(v['day'],range(153,157))
    q=v['rho_p']; P=v['auto_p']/np.median(v['auto_p'][ref])
    ix=(v['day']>=148)&(v['day']<=162)
    for ax,y in zip((a,b),(q,P)):
        ax.plot(v['day'][ix]-142,y[ix],'o-',label='C'+str(i),c=col,lw=1.2,ms=3.5)
    rr.append(['C'+str(i),fmt(np.median(q[ref])),fmt(q[154]),fmt(q[155]),percent(100*P[154:156].mean(),1)])
for ax in [a,b]:
    ax.axvspan(10.5,14.5,color=grey,alpha=.12)
    ax.set(xticks=[6,8,10,12,14,16,18,20],xlabel='Setembro de 1996')
a.set_ylabel('Correlação na banda p');b.set_ylabel('Potência / mediana')
a.legend(loc='lower left')
page(7,A1,'Os dois detetores perderam o mesmo sinal?',
'Uma perda de amplitude comum pode deixar os sinais bem correlacionados. A perda de correlação distingue uma perturbação mais complexa.',
r'Se um detetor medir sempre o dobro do outro, a correlação continua a ser um. A potência, pelo contrário, multiplica-se por quatro. Estes diagnósticos distinguem alterações no ganho de alterações na parte do sinal que os detetores têm em comum.',
r'Dividimos cada série em dias UTC de 4320 amostras. Entre 2,5 e 3,5 mHz, usámos os coeficientes complexos $u,v$ dos dois detetores. Medimos $\rho_p=\mathrm{Re}(u^\dagger v)/(\|u\|\|v\|)$ e a média das duas potências. A referência de cada calibração é a mediana diária fora de 11–14 de setembro, intervalo sombreado.',
tab(['Calibração',r'$\rho_p$ habitual','12 set.','13 set.','Potência em 12–13 set.'],rr),
'A primeira calibração perde quase toda a correlação nos dias 12 e 13. A segunda preserva uma componente comum, embora a potência também caia. Uma correlação elevada pode resultar de processamento comum. A série distribuída não permite reconstruir de forma única o que foi medido ou preenchido durante o incidente.',
'García et al. (2005), §§2.1 e 2.4 · common.csv, canais alinhados em UTC')
cut=fixed['cut4']
controls=[r for k,r in fixed.items() if k.startswith('control')]
yy=np.array([v['rms_nHz'] for v in controls])
a,b=plot(8,'a   Exclusões de quatro dias','b   Efeito em cada frequência')
a.hist(yy,bins=11,color=blue,alpha=.78)
a.axvline(cut['rms_nHz'],c=red,lw=2,label='11–14 set.')
a.set(xlabel='Deslocamento RMS (nHz)',ylabel='Blocos de controlo',xlim=(0,yy.max()*1.1))
a.legend(loc='upper right')
u=g.unpack(np.load(O/'parameters.npz')['all'])[0]
for l,color in enumerate([green,red,blue,violet]):
    b.plot(n-int(l>=2),1000*get_series(obs-u,l),'o-',color=color,ms=3,label='ℓ='+str(l),lw=1)
zero(b);b.set(xlabel='Ordem do modo',ylabel='Com máscara − integral (nHz)')
b.legend(ncol=2,loc='best',fontsize=7)
page(8,A1,'A anomalia mudou os centros medidos pelo GOLF?',
'Se os quatro dias perturbados enviesarem fortemente o ajuste, a deslocação dos centros ao retirá-los deverá exceder a de cortes correntes.',
r'Multiplicar a série por uma máscara temporal equivale a convoluir a sua transformada de Fourier com a da máscara. Criar uma lacuna pode deslocar a estimativa de um pico mesmo que a frequência física seja constante. É preciso medir o efeito normal de retirar dados antes de atribuir um desvio ao instrumento.',
r'Ajustámos 36 centros em C1–PM2 com e sem máscara de 11–14 de setembro. Mantivemos os instantes e subtraímos a média das amostras retidas. Repetimos o teste com 43 blocos de quatro dias fora da perturbação. Nos controlos usámos um único ponto de partida, contra três nas duas séries principais.',
tab(['Exclusão','RMS dos centros (nHz)',r'$\overline{\Delta\nu}_0$ (\uHz{})','Desdobr. (nHz)'],[[l,fmt(fixed[z]['rms_nHz'],2),fmt(fixed[z]['dnu'],5),fmt(fixed[z]['s_nHz'],2)] for l,z in [('Nenhuma','all'),('12–13 set.','12_13'),('11–14 set.','cut4')]]),
f'O deslocamento de {fmt(cut["rms_nHz"],2)} nHz é inferior ao mínimo de {fmt(yy.min(),2)} nHz dos controlos, cuja mediana é {fmt(np.median(yy),2)} nHz. A anomalia diária é clara, mas não observámos um desvio invulgar destes estimadores. Os cortes partilham amostras. Esta comparação não fornece um valor de significância formal.',
'C1–PM2 · mascaras.csv e catalog.csv · a máscara não comprime o tempo')
acf=result('acf');peaks=result('picos_acf')
a,b=plot(9,'a   Espectro de potência','b   Padrão das frequências')
sel=(g.F>=1900)&(g.F<=3600)
# The private run uses the actual time series. The portable copy contains
# only the power in the plotted band, with the original frequency grid.
if (O/'cut4_band.npz').exists():
    with np.load(O/'cut4_band.npz') as band:
        np.testing.assert_allclose(band['freq'],g.F[sel],rtol=0,atol=1e-10)
        power=band['power']
else:
    power=g.power(g.read()[1],(153*g.D,157*g.D))[sel]
np.savez_compressed(out/'cut4_band.npz',freq=g.F[sel],power=power)
z=gaussian_filter1d(power,1/g.df)
a.plot(g.F[sel]/1000,z/z.max(),c=navy,lw=.75)
a.set(xlabel='Frequência (mHz)',ylabel='Potência normalizada')
b.plot(acf['lag_uHz'],acf['ACF'],color=green,lw=1.25)
z=peaks[peaks['sigma']==1]
b.scatter(z['lag'],z['height'],c=red,s=22,zorder=3)
b.set(xlabel='Deslocamento (μHz)',ylabel='Autocorrelação',xlim=(0,300))
page(9,A1,'A repetição mais forte dá a separação radial?',
'Se o espectro fosse um pente regular de modos radiais, o máximo de autocorrelação perto de 135~'+r'\uHz{} coincidiria com a média dos intervalos radiais.',
r'Para altas ordens, $\nu_{n\ell}\simeq(n+\ell/2+\epsilon)\Delta\nu$. Os graus pares e ímpares alternam aproximadamente a cada meia separação. Um desvio que alinha picos potentes pode dominar a autocorrelação mesmo quando desalinha outros. A soma pondera todos os graus visíveis.',
r'Calculámos a transformada de Fourier da série com máscara. Entre 2 e 3,5 mHz suavizámos a potência com uma gaussiana de largura $\sigma$, retirámos a média da banda e normalizámos a autocorrelação pelo valor na origem. Procurámos máximos em três intervalos, 50–85, 105–165 e 240–295~\uHz{}. A figura usa $\sigma=1$~\uHz{}.',
tab([r'$\sigma$ (\uHz{})',r'Perto de $\dn/2$',r'Perto de $\dn$',r'Perto de $2\dn$'],[[fmt(s,1),*[fmt(v) for v in peaks['lag'][peaks['sigma']==s]]] for s in [.5,1,2]]),
r'A escala principal é estável perto de 135~\uHz{}, mas a estimativa obtida com os nove radiais é 134,305~\uHz{}. O máximo perto de meia separação muda de ramo com a suavização. A autocorrelação ajuda a encontrar as cristas e não substitui a identificação dos modos.',
'Capelo, §3.2 · Aerts et al. (2010), §3.4 · picos_acf.csv, intervalos em µHz')

