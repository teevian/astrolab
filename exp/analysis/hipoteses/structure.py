from book import *
M=load_models()
P={k:table(source(k)/'solar.profile')[::-1] for k in K}
H={k:table(source(k)/'LOGS/history.data') for k in K}
m1,m2,m3,m4=M.values()
pair=K[:2]
def x(k):return P[k]['radius']/M[k]['R']
b1='Estrutura solar'
a,b=plot(1,'a   Percurso evolutivo','b   Erros no ponto de calibração')
for k in pair:
    ln(a,k,10**H[k]['log_Teff'],H[k]['log_L'])
a.invert_xaxis();a.set(xlabel='Temperatura efetiva (K)',ylabel='log₁₀ (L / L solar)');a.legend()
a.plot(5772,0,'*',c=navy,ms=10)
for j,k in enumerate(pair):
    target=[.0231,.0181][j]
    f=10000*np.log([M[k]['L'],M[k]['R'],M[k]['ZX']/target])
    b.bar(np.arange(3)+.32*(j-.5),f,.32,color=colors[k],label=k)
zero(b);b.set(xticks=[0,1,2],xticklabels=['L','R','Z/X'],ylabel='10⁴ × resíduo logarítmico',ylim=(-1.6,1.6))
b.axhline(1.5,color=grey,ls=':',lw=1);b.axhline(-1.5,color=grey,ls=':',lw=1)
page(1,b1,'Raio e luminosidade fixam a composição do Sol?',
'Testamos duas misturas solares em M1 e M2. Se ambas reproduzirem o raio e a luminosidade atuais, teremos de recorrer ao interior do Sol para as distinguir. Em M3 e M4 testamos o transporte de momento angular.',
r'O hélio inicial $Y_0$ modifica o peso molecular médio. A fração inicial de metais $Z_0$ e a sua repartição alteram a opacidade. O parâmetro $\alpha$ da teoria do comprimento de mistura regula a eficiência do transporte de calor e afeta o raio. Estes efeitos permitem compensações.',
r'No MESA, calculámos a evolução de uma estrela de massa solar desde a pré-sequência principal até aos 4,57 mil milhões de anos. Em M1 (GS98) e M2 (AGSS09 fotossférica) usámos difusão, atmosfera de Eddington e os parâmetros da calibração de Broyden. Os alvos de $Z/X$ superficial são 0,0231 e 0,0181. Exigimos $|\ln(q/q_*)|<1{,}5\times10^{-4}$ para cada alvo $q_*$.',
tab(['Modelo',r'$Y_0$',r'$Z_0$',r'$\alpha$',r'$L/L_\odot$',r'$R/R_\odot$'],[[k,*[fmt(float(re.search('(?m)^  '+j+' = (.+)$',(source(k)/'inlist').read_text())[1].replace('d','e')),digits) for j,digits in [('initial_y',6),('initial_z',6),('mixing_length_alpha',5)]],fmt(M[k]['L'],6),fmt(M[k]['R'],6)] for k in pair]),
r'Ambas as misturas satisfazem as três tolerâncias. Ajustámos os parâmetros para reproduzir o raio e a luminosidade do Sol. A estrela no gráfico assinala a posição solar. Para escolher entre modelos precisamos de previsões que ficaram de fora da calibração. Usaremos o perfil sísmico do som antes de confrontar os picos do GOLF.',
'Capelo, §§1.1 e 2.3 · Grevesse e Sauval (1998) · Asplund et al. (2009) · inlist e history.data de M1 e M2')
a,b=plot(2,'a   Hidrogénio ainda disponível','b   Temperatura no interior')
for k in pair:
    ln(a,k,x(k),P[k]['x_mass_fraction_H'])
    ln(b,k,x(k),10**P[k]['logT']/1e6)
a.set(xlabel='Raio fracionário, r/R',ylabel='Fração mássica X');a.legend(loc='lower right')
b.set(xlabel='Raio fracionário, r/R',ylabel='Temperatura (milhões de K)');b.legend()
page(2,b1,'Resta a mesma fração de hidrogénio no centro?',
'Fixar a idade e a luminosidade atual não fixa o teor de hidrogénio no centro. A história da fusão e as abundâncias iniciais podem diferir.',
r'A fusão transforma hidrogénio em hélio. Ao longo da evolução, a composição central influencia a temperatura necessária para sustentar a estrela. A luminosidade à superfície hoje não determina a energia libertada em cada camada nos últimos milhares de milhões de anos.',
r'Lemos $X_c$, $T_c$ e $\rho_c$ na última linha de cada histórico. Para cada modelo calculámos $X_0=1-Y_0-Z_0$ e a variação local $X_0-X_c$. Verificámos ainda os perfis radiais na mesma idade. As curvas de temperatura quase coincidem nesta escala.',
tab(['Modelo',r'$X_0$',r'$X_c$',r'$X_0-X_c$',r'$T_c$ (MK)',r'$\rho_c$ (g/cm$^3$)'],[[k,fmt(v,5),fmt(M[k]['Xc'],5),fmt(v-M[k]['Xc'],5),fmt(M[k]['Tc']),fmt(M[k]['rhoc'],2)] for k,v in zip(pair,[1-sum(float(re.search('(?m)^  initial_'+j+' = (.+)$',(source(k)/'inlist').read_text())[1].replace('d','e')) for j in ('y','z')) for k in pair])]),
r'M1 tem menos hidrogénio central e uma temperatura central superior. Parte da diferença em $X_c$ já existia no início. Mesmo a variação local inclui a redistribuição de matéria. Para obter a massa total queimada seria preciso integrar a evolução nuclear em toda a estrela. Ambas as curvas são previsões.',
'Capelo e Lopes (2020) · MESA, colunas center_h1, log_cntr_T e log_cntr_Rho · solar.profile')
som=result('som_base')
a,b=plot(3,'a   Perfil da velocidade do som','b   Diferenças nos 37 raios')
for k in pair:
    u=splitrows(som,star=k)
    ln(a,k,u['r'],u['cmodel']/1e5)
    ln(b,k,u['r'],u['resid_pct'],marker='o',ms=2.5,lw=1.1)
a.scatter(basu[:,0],basu[:,1]/1e5,facecolor='none',edgecolor=navy,s=17,lw=.6,label='Basu')
a.legend(fontsize=7.6);a.set(xlabel='r/R',ylabel='Velocidade (km/s)')
b.axvspan(.65,.75,color=grey,alpha=.12);zero(b);b.legend();b.set(xlabel='r/R',ylabel='(Basu − modelo) / modelo (%)')
page(3,b1,'Que composição descreve melhor a velocidade do som?',
'Se as diferenças de composição deixarem uma assinatura estrutural, os resíduos da velocidade do som deverão distinguir M1 de M2 apesar da calibração comum.',
r'A velocidade adiabática do som satisfaz $c_s^2=\Gamma_1 P/\rho$. Num gás aproximadamente ideal depende de $T/\mu$. Uma alteração da mistura modifica a opacidade, a temperatura e o peso molecular médio. A inversão heliossísmica publicada por Basu e colaboradores fornece uma referência radial.',
r'Confirmámos a identidade entre $c_s$ e $P,\rho,\Gamma_1$ em cada célula. Interpolámos $c_s(r/R)$ por polinómios cúbicos locais PCHIP, sem extrapolar. Para cada ponto usámos $e_i=(c_{\mathrm{Basu},i}-c_i)/c_i$. Calculámos a raiz do erro quadrático médio, $\mathrm{RMS}=\sqrt{\sum_i e_i^2/37}$, e repetimos excluindo $0{,}65<r/R<0{,}75$.',
tab(['Modelo','RMS total','Fora da faixa','Maior desvio em módulo',r'$r/R$ do extremo'],[[k,percent(M[k]['rms_c'],3),percent(M[k]['rms_omit'],3),percent(abs(M[k]['peak']),3),fmt(M[k]['peak_r'])] for k in pair]),
r'M1 tem menos de metade do erro de M2. A diferença persiste ao omitir a região sombreada. Escolhemos M1 como referência estrutural. A inversão já contém informação sísmica e os raios estão correlacionados. Este RMS é um critério descritivo, sem interpretação direta como probabilidade.',
'Basu et al. (2009) · Capelo, §2.3.5, eq. 1 · som_base.csv')
a,b=plot(4,'a   Hélio na superfície','b   Base da convecção')
for ax,col,ref,sd,yl in [(a,'Y',.2485,.0035,'Fração mássica de hélio'),(b,'rz',.713,.001,'Raio da base / R')]:
    ax.axhspan(ref-sd,ref+sd,color=blue,alpha=.13)
    ax.axhline(ref,c=navy,lw=1,ls='--')
    for j,k in enumerate(pair):ax.scatter(j,M[k][col],s=60,c=colors[k],zorder=4)
    ax.set(xticks=[0,1],xticklabels=pair,ylabel=yl,xlim=(-.5,1.5))
page(4,b1,'O envelope solar confirma a escolha de M1?',
'O modelo com menor erro no som também deverá aproximar-se mais do hélio superficial e da profundidade da convecção, se a sua vantagem se estender ao envelope.',
r'A sedimentação microscópica reduz a abundância de hélio na superfície. A convecção mistura as camadas exteriores. A localização da base depende, entre outros fatores, da opacidade que determina o gradiente necessário para transportar energia por radiação. Um raio de base maior corresponde a um envelope convectivo menos profundo.',
r'Somámos as frações superficiais de $^3$He e $^4$He. Dividimos o raio da base convectiva pelo raio fotosférico do mesmo modelo. As faixas azuis representam as referências sísmicas compiladas por Vinyoles et al., $Y_s=0{,}2485\pm0{,}0035$ e $r_{\rm cz}/R=0{,}713\pm0{,}001$.',
tab(['Modelo',r'$Y_s$',r'$Y_s-0{,}2485$',r'$r_{\rm cz}/R$',r'Profundidade $1-r_{\rm cz}/R$'],[[k,fmt(M[k]['Y'],5),fmt(M[k]['Y']-.2485,5),fmt(M[k]['rz'],5),fmt(1-M[k]['rz'],5)] for k in pair]),
'A preferência mantém-se, mas M1 subestima o hélio superficial e deixa a base convectiva acima da posição inferida. Os dois modelos têm limitações estruturais. Os erros de referência não incluem toda a incerteza teórica. Não se pode atribuir a discrepância exclusivamente à opacidade.',
'Vinyoles et al. (2017), tabela 4 · B16_estrutura.csv, coluna solar · modelos_base.csv')
a,b=plot(5,'a   Tempo acústico acumulado','b   Último centésimo do raio')
for k in pair:
    u,v=times(source(k));ln(a,k,u,v);ln(b,k,u,v)
a.set(xlim=(0,1.01),xlabel='r/R',ylabel='Tempo (s)');b.set(xlim=(.99,1.0007),ylim=(3050,3660),xlabel='r/R',ylabel='Tempo (s)')
a.legend();b.axvline(1,c=navy,lw=.9,ls=':');b.set_xticks([.990,.993,.996,.999])
page(5,b1,'Quanto pesa o último 1\% do raio solar?',
'Uma camada fina pode contribuir desproporcionalmente para o período acústico porque o som se propaga mais devagar junto à superfície.',
r'Para um modo p radial de alta ordem, $k_r\simeq 2\pi\nu/c_s$. A diferença de fase acumulada entre ordens consecutivas aproxima-se de $\pi$. Desprezando a variação da fase de reflexão, resulta $\Delta\nu_{\rm as}\simeq(2T)^{-1}$, com $T=\int_0^R\dd r/c_s$. Cada quilómetro contribui em proporção a $1/c_s$.',
r'Usámos a malha do ficheiro de pulsações, incluindo o ponto central. Integrámos por trapézios e interpolámos o tempo acumulado a $0{,}99R$ e $R$. Repetimos o cálculo até ao último ponto atmosférico. Calculámos também a média radial direta no GYRE, para $n=15$ a 23.',
tab(['Modelo',r'$T(R)$ (s)','Último 1\%',r'$1/[2T(R)]$',r'$1/(2T_{\rm fim})$','GYRE'],[[k,fmt(M[k]['T'],1),percent(100*M[k]['outer']/M[k]['T']),fmt(M[k]['asym'],2),fmt(M[k]['atm'],2),fmt(M[k]['Dnu'],2)] for k in pair]),
r'As três últimas colunas dão separações em \uHz{}. O último 1\% do raio pesa cerca de 12\% no tempo de viagem. Avançar o limite de integração aproxima a estimativa das frequências calculadas, mas a posição da última célula é uma convenção numérica. A fase de reflexão depende da frequência.',
'Aerts et al. (2010), §3.4, eqs. 3.216–3.217 · solar.mesa e modelos_base.csv')

