from book import *
M=load_models()
B=result('bandas')
S=['GOLF']+K
A1='Modos acústicos'
a,b=plot(10,'a   Diagrama échelle do GOLF','b   Erro na separação média')
for j,c in enumerate(co):
    v=get_series(obs,j)
    a.scatter((v-30)%135+30,v/1000,s=16,c=c,label='ℓ='+str(j))
a.set(xlabel='Frequência dobrada a 135 μHz¹',ylabel='Frequência (mHz)',ylim=(2.1,3.85))
a.legend(ncol=2,loc='upper left',fontsize=7)
def band(k,j=0):return subset(B,star=k,l=j)
for k in K:ln(b,k,range(4),[band(k,j)['full']-band('GOLF',j)['full'] for j in range(4)],marker='o')
b.set(xticks=range(4),xlabel='Grau ℓ',ylabel='GYRE − GOLF (μHz)',ylim=(.42,1.04));b.legend(ncol=2)
page(10,A1,'Os modelos reproduzem a grande separação?',
r'A separação média entre modos consecutivos do mesmo grau deve aproximar-se do valor solar quando comparamos exatamente as mesmas ordens.',
r'No diagrama échelle dobramos o eixo das frequências com um período fixo. Uma sequência com espaçamento igual a esse período forma uma crista vertical. A curvatura revela que as fases acústicas variam com a frequência. O valor de 135~\uHz{} usado na figura não entra na medição.',
r'Ajustámos 18 pares de picos com perfis lorentzianos e fundo local. Para a potência $P$ de média prevista $S$, minimizámos a soma de $\ln S+P/S$. Limitámos os centros a 2~\uHz{} de Lazrek et al. Usámos $n=15$ a 23 para os graus 0 e 1 e 14 a 22 para 2 e 3. Cada média usa oito diferenças. Para os radiais resulta $(\nu_{23,0}-\nu_{15,0})/8$.',
tab(['Média em µHz']+['Grau '+str(i) for i in range(4)],[[k]+[fmt(band(k,i)['full']) for i in range(4)] for k in S]),
r'M2 aproxima-se mais da média radial, mas ainda a excede em 0,598~\uHz{}. Todos os modelos sobrestimam a média nos quatro graus. A pequena diferença entre modelos é uma questão distinta do desvio que todos partilham. A identificação dos modos é guiada por um catálogo solar.',
'Lazrek et al. (1997) · bandas.csv e modos_base.csv · ¹ origem da dobra em 30 µHz')
a=plot(11,'Intervalos radiais consecutivos')
for k in K:ln(a,k,n[:-1],np.diff(get_series(fields(get_modes(k,'base')),0)),marker='.')
z=result('intervalos')
a.errorbar(z['n'],z['dnu'],yerr=z['sigma'],color=navy,fmt='o-',label='GOLF',capsize=3)
a.set(xlabel='Ordem inferior do intervalo',ylabel='Separação (μHz)',xticks=n[:-1]);a.legend(ncol=5,loc='upper left');a.set_ylim(top=137.5)
page(11,A1,'A escolha da banda muda a conclusão?',
r'Uma única média pode ocultar diferenças entre a parte baixa e a parte alta do espectro.',
r'A reflexão das ondas perto da superfície depende da frequência. Gradientes localizados no interior também podem produzir variações oscilatórias. Oito intervalos permitem verificar a variação local, mas não localizar a camada que a causa.',
r'Dividimos os intervalos em dois grupos de quatro, com a ordem 19 como fronteira. Calculámos também o declive de uma reta ajustada aos nove centros sem pesos. Esse declive usa os pontos interiores, enquanto a média das diferenças depende apenas dos extremos. As barras representam um desvio padrão simulado por intervalo.',
tab(['Em µHz','15–19','19–23','Declive','RMS dos 8 erros'],[[k]+[fmt(band(k)[c]) for c in ['low','high','linear']]+[fmt(M[k]['err8']) if k in K else '—'] for k in S]),
r'A separação medida pelo GOLF aumenta 0,931~\uHz{} entre bandas. M1 sobe 1,363 e M2 sobe 1,452~\uHz{}. Os dois modelos exageram a subida. Um deslocamento constante das frequências desapareceria ao subtrair ordens consecutivas e não explicaria este resultado.',
'bandas.csv · intervalos.csv · modelos_base.csv, coluna err8')
C=np.loadtxt(Q/'correlation.csv',delimiter=',')
V=np.loadtxt(Q/'covariance.csv',delimiter=',')
a,b=plot(12,'a   Correlação dos intervalos','b   Média de oito diferenças')
im=a.imshow(C,vmin=-1,vmax=1,cmap='RdBu',origin='lower');a.grid(False)
a.set(xticks=n[:-1:2],yticks=n[:-1:2]);im.set_extent([14.5,22.5,14.5,22.5]);a.set(xlim=(14.5,22.5),ylim=(14.5,22.5),xlabel='Ordem inferior')
a.figure.colorbar(im,ax=a,shrink=.82)
u=np.diff(cpert[::,::2,0],axis=1).mean(1)
b.hist((u-u.mean())*1000,bins=19,color=green);b.set(xlabel='Desvio à média (nHz)',ylabel='Simulações')
page(12,A1,'São independentes os oito intervalos?',
r'O erro de um centro entra com sinais opostos em duas diferenças vizinhas. Ignorar essa correlação aumenta a incerteza atribuída à média.',
r'Se o centro de ordem 18 subir, o intervalo 17–18 alarga e 18–19 estreita. A soma cancela esse erro. Para a matriz de covariâncias $C$ dos intervalos, a variância da média é $\sum_{ij}C_{ij}/64$. Tratar os intervalos como independentes retém apenas a diagonal.',
r'Repetimos a extração dos centros em 300 espectros simulados com desdobramento injetado de 400 nHz. Mantivemos os nove centros de cada realização juntos. Calculámos a covariância amostral das diferenças e verificámos a média diretamente pelos dois extremos.',
tab(['Estimativa','Desvio padrão da média (µHz)'],[[l,fmt(v,5)] for l,v in [('Só a diagonal',np.sqrt(np.trace(V))/8),('Matriz completa',np.sqrt(V.sum())/8),('Dois extremos',np.std((real[:,16,0]-real[:,0,0])/8,ddof=1))]]),
r'A média radial é $134{,}305\pm0{,}015$~\uHz{} nas condições simuladas. A incerteza descreve o ruído do ajuste. Não abrange mudanças do perfil de linha, atividade solar, incerteza do modelo nem a variação física entre ordens.',
'correlation.csv · covariance.csv · mc_centres.npy · correlação de −1 a +1')
a=plot(13,'Separação radial antes e depois de igualar a escala de densidade')
for i,k in enumerate(K):
    ln(a,k,[0,1],[M[k]['Dnu'],M[k]['scaled']],marker='o')
a.set(xticks=[0,1],xticklabels=['Raio calculado','Escala de um raio solar'],ylabel='Separação (μHz)',xlim=(-.5,1.5));a.legend(ncol=2)
page(13,A1,'O raio explica a diferença entre M3 e M4?',
r'Se dois modelos tiverem perfis adimensionais semelhantes, corrigir a densidade média deve aproximar as suas separações.',
r'Em estrelas homólogas, a velocidade do som escala com a raiz de $GM/R$. O tempo de travessia cresce como $\sqrt{R^3/(GM)}$. À mesma massa, comparamos por isso $\Delta\nu (R/R_\odot)^{3/2}$. Trata-se de uma aproximação que conserva a forma adimensional do perfil.',
r'Usámos o raio final de cada evolução MESA e a média radial calculada pelo GYRE. Aplicámos a transformação depois do cálculo, sem recalibrar o modelo. O teste considera as diferenças dentro de cada par.',
tab(['Modelo',r'$R/R_\odot$','Original (µHz)','Reescalada (µHz)'],vals(M,[('R',6),('Dnu',5),('scaled',5)])),
r'Em M3 e M4, o contraste absoluto cai de 0,100 para 0,005~\uHz{} e muda de sinal. Em M1 e M2 passa de 0,106 a cerca de 0,101~\uHz{}. A diferença bruta do par rotativo seria uma evidência fraca de alteração da cavidade interna pelo transporte angular.',
'Teste de homologia a massa fixa · modelos_base.csv, colunas R, Dnu e scaled')
a,b=plot(14,'a   Par de graus 0 e 2','b   Par de graus 1 e 3')
for i,ax in enumerate([a,b]):
    for k in K:
        v=fields(get_modes(k,'base'))[i::2];ln(ax,k,n,v[:,0]-v[:,1])
    v=obs[i::2];ax.plot(n,v[:,0]-v[:,1],'o',c=navy,label='GOLF');ax.set(xlabel='Ordem do primeiro modo',ylabel='Diferença (μHz)',xticks=n[::2])
a.legend(ncol=3,fontsize=7)
page(14,'Interior','As pequenas separações distinguem as misturas?',
r'Um modo radial e um quadrupolar de frequência próxima percorrem regiões centrais diferentes. A diferença entre os centros testa informação ausente da grande separação.',
r'Os modos não radiais têm um ponto de retorno interior. Na aproximação assintótica, a pequena separação depende de uma integral de $(dc/dr)/r$, que dá peso às camadas profundas. Idade, composição e mistura química alteram esse gradiente.',
r'Em cada par calculámos $d_{\ell,\ell+2}=\nu_{n,\ell}-\nu_{n-1,\ell+2}$. Usámos os mesmos nove pares por sequência no GOLF e nas previsões adiabáticas sem correção. A tabela mostra médias aritméticas.',
tab(['Série',r'$d_{02}$ (µHz)',r'$d_{13}$ (µHz)'],[['GOLF']+[fmt(np.mean(obs[i::2,0]-obs[i::2,1])) for i in range(2)]]+vals(M,[('d02',3),('d13',3)])),
r'M1 aproxima-se mais do GOLF do que M2 nas duas médias. Isso não assegura que a variação com a ordem esteja correta. Os modos de grau 3 têm visibilidade reduzida no disco integrado. Para comparar as misturas damos mais peso à sequência 0–2 e verificamos a seguir se o resultado persiste ao dividir pela escala acústica local.',
'Aerts et al. (2010), §3.4 · modos_base.csv · modelos_base.csv')
r=result('razoes_base');I=result('incertezas')
a,b=plot(15,'a   Razão de separações','b   Erro de M1 menos erro de M2')
for k in K:
    t=splitrows(r,star=k,cat='golf',ratio='r02');ln(a,k,t['n'],t['pred'])
a.scatter(t['n'],t['obs'],c=navy,label='GOLF');a.set(xlabel='Ordem radial',ylabel='r₀₂',xticks=range(16,23));a.legend(ncol=3,fontsize=7)
for i,s in enumerate(['r02','r01','r10']):
    v=subset(I,test=s);b.plot([i,i],np.array([v['low'],v['high']])*1000,c=grey,lw=3);b.scatter(i,1000*v['difference'],c=red,zorder=3)
zero(b);b.set(xticks=range(3),xticklabels=['r₀₂','r₀₁','r₁₀'],xlim=(-.5,2.5),ylabel='Diferença de RMS × 1000')
page(15,'Interior','Que razão favorece M1 de forma mais estável?',
r'Se o contraste é interno, deverá persistir em combinações pouco sensíveis à fase das camadas exteriores.',
r'A razão $r_{02}=d_{02}/(\nu_{n,1}-\nu_{n-1,1})$ divide a diferença pela escala local. As razões de cinco pontos $r_{01}$ e $r_{10}$ alternam radiais e dipolos com pesos proporcionais a 1, −4, 6, −4, 1. Estas combinações atenuam uma fase externa suave comum aos graus.',
r'Interpolámos as curvas teóricas à frequência observada por cúbicas de Hermite que preservam a forma. Comparámos sete ordens, 16–22. Repetimos o teste com 300 vetores de erros GOLF centrados, iguais para M1 e M2. Os segmentos mostram os percentis 2,5 e 97,5 das diferenças de RMS.',
tab(['RMS × 1000','GOLF 02','GOLF 01','GOLF 10','BiSON 02'],[[k]+[fmt(M[k][v]*1000) for v in ['golf02','golf01','golf10','bison02']] for k in K]),
r'M1 supera M2 em 299 de 300 realizações para $r_{02}$, em 259 para $r_{01}$ e em 263 para $r_{10}$. Apenas o intervalo de $r_{02}$ exclui zero. As três razões partilham frequências. Somar as contagens como se fossem testes independentes exageraria a evidência.',
'Roxburgh e Vorontsov (2013) · razoes_base.csv · incertezas.csv · diagnostics.py')

z=result('superficie_base')
a,b=plot(16,'a   Frequências originais','b   Após correção por dipolos')
for k in K:
    t=splitrows(z,star=k)
    for ax,c in zip([a,b],['raw','corrected']):
        ax.scatter(t['GOLF']/1000,t[c]-t['GOLF'],c=colors[k],s=11,label=k)
for ax in [a,b]:zero(ax);ax.set(xlabel='Frequência GOLF (mHz)',ylabel='Erro (μHz)')
a.set_ylim(top=13);a.legend(ncol=2,loc='upper left')
page(16,'Superfície','A correção exterior muda o modelo preferido?',
r'Se o erro nas frequências for dominado por uma fase superficial, uma correção estimada com dipolos deverá melhorar também modos de outros graus.',
r'Os modos de baixo grau atravessam as camadas superficiais com geometrias semelhantes. A mesma perturbação afeta mais os modos de menor inércia. Usámos a forma de Ball e Gizon, $\delta\nu=(a/x+b x^3)/I$, com $x=\nu/(3000\,\mathrm{\mu Hz})$ e a inércia normalizada do GYRE.',
r'Ajustámos dois coeficientes por modelo por mínimos quadrados sem pesos aos 14 dipolos BiSON de ordens 12 a 25. Somámos a correção às previsões de 27 modos GOLF de graus 0, 2 e 3, excluídos do ajuste. Todos estão dentro da banda de treino. A tabela mostra RMS em µHz. As três últimas colunas separam os resíduos corrigidos por grau.',
tab(['Modelo','Original','Corrigido','Grau 0','Grau 2','Grau 3'],vals(M,[(c,3) for c in ['raw27','bg27','bg0','bg2','bg3']])),
r'M2 apresenta menor erro antes da correção e M1 depois. A transferência para os três graus favorece M1 dentro do par de composição. M3 fica próximo de M1, mas a diferença de protocolos evolutivos impede atribuir essa proximidade à rotação. A correção é empírica.',
'Ball e Gizon (2014), A&A 568, A123 · Broomhall et al. (2009) · superficie_base.csv'.replace('&',r'\&'))
a,b=plot(17,'a   Erros emparelhados','b   Retirar uma ordem GOLF')
reps=result('repeticoes');omis=result('omissoes')
rows=[]
for j,(s,l) in enumerate([('raw','Original'),('long','12–25'),('short','14–23')]):
    t=splitrows(reps,test=s);v=subset(I,test=s)
    a.hist(t['M1']-t['M2'],bins=17,label=l,color=[grey,green,red][j],alpha=.78)
    rows.append([l,fmt(v['difference']),fmt(v['low']),fmt(v['high']),str(v['first_smaller'])+'/300'])
a.axvline(0,c=navy,ls='--',lw=.8);a.legend(loc='upper center',bbox_to_anchor=(.60,1));a.set(xlabel='RMS de M1 − RMS de M2 (μHz)',ylabel='Realizações')
for k in K[:2]:
    t=splitrows(omis,kind='observed',band='long',star=k);ln(b,k,t['order'],t['rms'],marker='o')
b.legend(ncol=2,loc='center');b.set(xlabel='Ordem retirada',ylabel='RMS (μHz)',xticks=n[::2])
page(17,'Superfície','A preferência por M1 depende de uma só ordem?',
r'Uma preferência estável deverá sobreviver a alterações da banda de treino, à remoção de ordens e a perturbações dos dois catálogos.',
r'O termo cúbico cresce depressa com a frequência. Os dipolos de maior ordem podem assim dominar o ajuste. Se o resultado depender de um único dipolo, omiti-lo pode inverter a preferência entre as misturas.',
r'Repetimos o ajuste com dez dipolos, de 14 a 23. Omitimos depois, à vez, cada dipolo ou cada grupo de três modos de teste. Nas 300 simulações mantivemos os erros dos centros GOLF emparelhados e usámos erros gaussianos independentes com os desvios publicados pelo BiSON. A tabela dá a diferença M1 menos M2 em µHz e os percentis simulados.',
tab(['Treino','Medida','P2,5','P97,5','M1 melhor'],rows),
r'A mudança de preferência persiste nas duas bandas. Omitir uma ordem de teste também mantém a vantagem de M1. As repetições pressupõem a mesma lei de superfície e não incluem um desvio sistemático entre as épocas dos instrumentos. A contagem não é uma probabilidade de M1 ser verdadeiro.',
'robustness.py · repeticoes.csv · omissoes.csv · incertezas.csv · controlo independente por QR em check.py')
p=result('projecao');rows=[]
a,b=plot(18,'a   Diferença M1 − M2','b   Componente restante')
for k in K[:2]:
    v=splitrows(p,basis=k);x=np.arange(1,len(v)+1)
    if k=='M1':a.scatter(x,v['difference'],c=navy,label='Total',s=13)
    ln(a,k,x,v['smooth']);ln(b,k,x,v['remaining'],marker='.')
    y,w=rms(v['difference']),rms(v['remaining'])
    rows.append([k,fmt(y),fmt(w),percent(100*(1-(w/y)**2))])
for ax in [a,b]:zero(ax);ax.set(xlabel='Índice do modo no catálogo',ylabel='Diferença (μHz)')
a.legend(ncol=3,fontsize=7)
page(18,'Superfície','Quanto do contraste pode a correção absorver?',
r'Duas estruturas físicas diferentes podem gerar uma diferença de frequências quase toda representável pela mesma função usada para corrigir a superfície.',
r'Se $d$ é o vetor de diferenças entre modelos e $B$ contém as duas funções de superfície, $BB^+d$ é a projeção de mínimos quadrados. A componente perpendicular é o que esta correção não consegue imitar. Uma projeção grande indica ambiguidade na origem física do sinal.',
r'Usámos apenas as 27 previsões teóricas de cada modelo, agrupadas por ordem e pelos graus 0, 2 e 3. Construímos a base com as inércias e frequências de M1 e depois de M2. Medimos a fração da soma dos quadrados removida. Aqui a projeção é estimada e avaliada nos mesmos pontos.',
tab(['Base','RMS total (µHz)','RMS restante (µHz)','Fração removida'],rows),
r'Mais de 98\% da norma quadrática é representável por dois termos suaves. Isso não localiza 98\% da diferença à superfície. Justifica cruzar a validação de frequências com a inversão da velocidade do som e com $r_{02}$, que impõem restrições diferentes à estrutura.',
'projecao.csv · modos na ordem de superficie_base.csv · diagnóstico geométrico sem ajuste a observações')
R=K[2:];area='Rotação solar'
a,b=plot(19,'a   Momento angular total','b   Período à superfície')
rows=[]
for k in R:
    h=table(source(k)/'LOGS/history.data');age=h['star_age']/1e9;j=h['total_angular_momentum']/1e48
    ln(a,k,age,j);ln(b,k,age,2*np.pi/h['surf_avg_omega']/86400)
    rows.append([k,fmt(j[0]),fmt(j[-1]),percent(100*(1-j[-1]/j[0]),1),fmt(M[k]['day'],2)])
for ax,y in zip([a,b],['J (10⁴⁸ g cm² s⁻¹)','Período (dias)']):ax.set(xlabel='Idade (mil milhões de anos)',ylabel=y);ax.legend()
page(19,area,'Pode o vento travar mais e a superfície rodar mais?',
r'Um acoplamento interno eficiente pode manter a superfície em rotação mais rápida mesmo quando o vento remove mais momento angular total.',
r'O vento trava o envelope. No regime não saturado, o módulo do binário cresce como $\Omega^3$ a massa e raio fixos. Se o interior ficar desacoplado, conserva uma reserva de momento angular enquanto a superfície abranda. Se houver transporte para fora, o envelope pode sustentar uma rotação maior e continuar sujeito a uma travagem intensa.',
r'Partimos do mesmo precursor GS98, com período imposto de oito dias e a mesma lei de vento. M3 inclui transporte hidrodinâmico. Em M4 ativámos os termos químico e angular de Spruit–Tayler. Comparámos o primeiro registo após o reinício com o último. As unidades de momento angular são as do gráfico.',
tab(['Modelo','J inicial','J final','Perda','Período final (d)'],rows),
r'M4 perde quase dois terços do momento angular inicial e termina com uma superfície cerca de 1,9 vezes mais rápida do que M3. O momento angular total e a rotação do envelope medem regiões diferentes. O contraste testa a prescrição conjunta para este vento e este estado inicial.',
'Spruit (2002) · inlist de M3 e M4 · history.data · vento em engine/rotation')
a=plot(20,'Rotação sideral no fim da evolução')
for k in R:
    p=table(source(k)/'solar.profile')
    ln(a,k,p['radius']/M[k]['R'],p['omega']*1e9/(2*np.pi))
a.axvspan(.25,.65,color=light,alpha=.6);a.axhline(430,c=navy,ls=':',label='430 nHz')
a.set(xlabel='Raio fracionário',ylabel='Ω / 2π (nHz)');a.legend(ncol=3)
page(20,area,'Qual dos interiores se aproxima da rotação solar?',
r'O transporte adicional de M4 deve reduzir a rotação diferencial na região radiativa acessível às inversões solares.',
r'As inversões heliossísmicas indicam rotação aproximadamente uniforme em grande parte da zona radiativa. Adotámos 430 nHz como escala sideral de referência. Os modos observados medem integrais ponderadas da rotação e têm sensibilidade limitada ao centro.',
r'Interpolámos a frequência angular dividida por $2\pi$ em 401 pontos equidistantes de 0,25 a 0,65 raios estelares. Medimos a média e o RMS dos desvios a 430 nHz. A linha pontilhada é uma referência constante. A região sombreada identifica o domínio da comparação.',
tab(['Em nHz','Centro','Média radiativa','RMS face a 430'],[[k]+[fmt(M[k][v],1) for v in ['center','mean_rad','rms430']] for k in R]),
r'M4 reduz o desvio de cerca de 889 para 35 nHz. A rotação central ainda ultrapassa 1100 nHz. O bom resultado na região sombreada não autoriza extrapolar uma rotação rígida até ao centro nem identifica o mecanismo de transporte. Os 401 pontos não são medições independentes.',
'Perfis MESA · solar.profile e modelos_base.csv · referência aproximada da região radiativa, Howe (2009)')
L=result('larguras');G=result('graus')
a,b=plot(21,'a   Injeção de 400 nHz','b   Amplitude entre graus')
a.hist(md['s_uHz']*1000,bins=20,color=green);a.axvline(400,c=navy,ls='--');a.set(xlabel='Desdobramento recuperado (nHz)',ylabel='Simulações')
b.hist(G['span'][1:],bins=18,color=blue);b.axvline(G[0]['span'],c=red,label='GOLF');b.legend();b.set(xlabel='Máximo − mínimo (nHz)',ylabel='Simulações')
rows=[]
for j,l in enumerate(['Comum por par','Uma por modo']):
    v=subset(L,separate=j,null=0);w=subset(L,separate=j,null=1)
    rows.append([l,fmt(v['split_nHz'],2),fmt(2*(w['nll']-v['nll']),2)])
page(21,area,'O GOLF distingue rotação de alargamento dos picos?',
r'O desdobramento das componentes azimutais deverá melhorar o ajuste mesmo permitindo que cada modo tenha largura própria.',
r'Em primeira ordem, $\nu_{n\ell m}\simeq\nu_{n\ell}+m s_{n\ell}$. No disco integrado só algumas componentes têm visibilidade apreciável. Quando se sobrepõem, aumentar a largura pode imitar parte do desdobramento. Aqui $s$ é sinódico, no referencial do observador.',
r'Ajustámos um desdobramento comum aos modos não radiais e repetimos com valor nulo. O ganho é o dobro da redução do custo logarítmico. Simulámos 300 espectros sem rotação e 300 com 400 nHz para a largura comum por par. Noutro teste, libertámos um valor por grau em 150 simulações de taxa única.',
tab(['Largura','Desdobramento (nHz)','Ganho'],rows),
f'Nenhum dos 300 casos nulos atingiu o ganho do primeiro ajuste. A mudança de largura desloca o resultado em 24 nHz, contra {fmt(np.std(md["s_uHz"]*1000,ddof=1),1)} nHz de dispersão simulada. Por grau obtivemos 422, 371 e 402 nHz. Em {sum(G["span"][1:]>=G[0]["span"])} de 150 simulações a amplitude foi pelo menos tão grande. Há sinal de rotação, mas a diferença entre graus é inconclusiva.',
'larguras.csv · graus.csv · mc.csv · simulações com janela de quatro dias excluídos')

z=result('rotation_base')
def primary(z,k,j):return subset(z,channel=1,mask='cut4',single=1,free=j,template=k)
def diff(z,j):return primary(z,'M3',j)['nll']-primary(z,'M4',j)['nll']
a,b=plot(22,'a   Velocidade prevista','b   Amplitude ajustada')
rows=[]
for j,ax in enumerate([a,b]):
    q=splitrows(z,free=j);d=splitrows(q,template='M3')['nll']-splitrows(q,template='M4')['nll']
    ax.bar(np.arange(1,17),d,color=[violet,blue][j]);zero(ax)
    ax.set(xlabel='Variante do ajuste',ylabel='Custo M3 − custo M4',xticks=[1,4,8,12,16])
    rows.append([['Fixa','Livre'][j],fmt(diff(z,j)),fmt(d.min()),fmt(d.max()),fmt(primary(z,'M3',j)['scale']),fmt(primary(z,'M4',j)['scale'])])
page(22,area,'O GOLF prefere a forma do perfil de M4?',
r'Se o espectro distinguir a dependência da rotação com a profundidade, M4 deverá conservar a vantagem quando ambos puderem ajustar a amplitude.',
r'Cada modo mede a rotação com uma ponderação radial própria. Uma diferença quase constante entre desdobramentos pode resultar apenas da velocidade global. Aplicámos $s_{\mathrm{sin}}=q s_{\mathrm{sid}}-31{,}69$ em nHz, com a correção orbital feita depois de multiplicar a previsão sideral por $q$.',
r'Ajustámos os 18 pares de modos com $q=1$ ou com um fator comum livre. Cruzámos quatro canais, duas máscaras e duas escolhas de largura. Uma diferença de custo negativa favorece M3. A coluna principal usa C1–PM2 com corte e uma largura por par, tal como os fatores indicados.',
tab(['Escala','Principal','Mínimo','Máximo','q de M3','q de M4'],rows),
r'Com velocidades previstas, M4 vence em todas as variantes. Uma previsão constante de 397 nHz melhora ainda o custo principal de M4 em 1,69. Com escala livre, M3 passa ligeiramente à frente. As médias ajustadas ficam em 398,79 e 398,56 nHz. A preferência inicial depende sobretudo da amplitude. As 16 variantes reutilizam a mesma observação.',
'rotation_base.csv · ordem do ficheiro por canal, máscara e largura · custo igual ao negativo do logaritmo da verosimilhança aproximada')
a=plot(23,'Identificação correta do modelo injetado')
inj=result('injections');same=result('same_amplitude')
rows=[]
for i,(l,q) in enumerate([('Escala fixa',splitrows(inj,free=0)),('Escala livre',splitrows(inj,free=1)),('Médias iguais',same)]):
    counts=[]
    for j,k in enumerate(R):
        d=splitrows(q,truth=k)['delta'];v=sum(d*(2*j-1)>0)
        counts.append(v);a.bar(i+(j-.5)*.32,100*v/len(d),width=.31,color=colors[k],label=k if i==0 else None)
    rows.append([l]+[str(y)+'/'+str(len(d)) for y in counts]+[percent(50*sum(counts)/len(d))])
a.axhline(50,c=navy,ls='--',label='Escolha ao acaso');a.set(xticks=range(3),xticklabels=[r[0] for r in rows],ylabel='Acertos (%)',ylim=(0,130));a.legend(ncol=3,loc='upper center')
page(23,area,'Recuperamos o modelo quando sabemos a resposta?',
r'Se os 183 dias forem suficientes para identificar a forma dos desdobramentos, a escolha entre M3 e M4 deve superar claramente o acaso mesmo a igual amplitude média.',
r'Um espectro simulado permite conhecer a resposta correta. Manter a mesma realização de ruído ao trocar a rotação isola o efeito da troca de modelo. A simulação testa o poder do método para os perfis de linha e visibilidades adotados.',
r'Gerámos 100 pares com as previsões originais e ajustámos ambos os modelos com escala fixa ou livre. Depois igualámos as médias sinódicas a 395,36 nHz antes de gerar 200 pares adicionais, ajustados com escala livre. Aplicámos a máscara de quatro dias. Contámos apenas qual dos dois modelos teve menor custo.',
tab(['Experiência','Verdade M3','Verdade M4','Acerto global'],rows),
f'Quando a diferença de velocidade é removida, acertamos em {sum(counts)} de 400 espectros. Os pares partilham ruído, pelo que não são 400 ensaios independentes. Neste protocolo, a forma por si só discrimina pouco. O resultado não demonstra equivalência física nem constitui uma deteção do mecanismo de Spruit–Tayler.',
'injections.csv e same_amplitude.csv · comparação binária pelo sinal de delta · excluída a terceira hipótese uniforme')
t=read(E/'study/transport/howe_splitting.csv')
a=plot(24,'Desdobramentos sinódicos de baixa ordem')
for k in R:ln(a,k,[1,2,3],[M[k]['low'+str(i)] for i in [1,2,3]],marker='o')
a.errorbar(t['l'],t['synodic_nHz'],yerr=[t['error_minus_nHz'],t['error_plus_nHz']],fmt='o',capsize=4,c=navy,label='BiSON')
a.set(xticks=[1,2,3],ylabel='Desdobramento (nHz)',xlabel='Grau',ylim=(365,635));a.legend(ncol=3)
page(24,area,'As ordens baixas do BiSON confirmam a tendência?',
r'Uma velocidade global excessiva em M3 deverá refletir-se também em modos de ordem mais baixa medidos por outro instrumento.',
r'A profundidade de retorno varia com a frequência e o grau. Comparar outra banda muda a ponderação da rotação. Os desdobramentos siderais do GYRE têm de ser convertidos para o referencial sinódico antes da comparação.',
r'Calculámos a média simples das oito previsões por grau de $n=8$ a 15, sem reajustar a rotação. Subtraímos uma frequência orbital anual. Comparamos com os valores publicados por Howe et al. e as respetivas incertezas assimétricas. Não reproduzimos a ponderação do ajuste original.',
tab(['Em nHz','BiSON','M3','M4'],[[str(i)+'º grau',fmt(t[i-1]['synodic_nHz'],1)]+[fmt(M[k]['low'+str(i)],1) for k in R] for i in range(1,4)]),
r'M3 excede as três referências em mais de 150 nHz. M4 fica sistematicamente acima, por cerca de 7 a 18 nHz. A comparação externa reforça a preferência pela escala de rotação de M4 e revela um desvio residual. A média por grau não basta para reconstruir o perfil radial.',
'Howe et al. (2023), MNRAS 526, 1447 · doi 10.1093/mnras/stad2753 · howe_splitting.csv')
a=plot(25,'Espaçamentos consecutivos em período')
j=np.arange(15,26);rows=[]
for k in K:
    d=modes(D/'spectra'/k/'g_normal');p=np.array([1e6/d[-i,1]['Refreq'] for i in j])
    ln(a,k,j[:-1],np.diff(p),marker='.')
    rows.append([k,fmt(M[k]['periodgap'],2),fmt(np.diff(p).min(),2),fmt(np.diff(p).max(),2)])
a.set(xlabel='Valor absoluto da ordem inicial',ylabel='Intervalo (s)',xticks=j[:-1]);a.legend(ncol=2)
page(25,'Modos de gravidade','Os modelos preveem períodos g distinguíveis?',
r'A estrutura da região radiativa deve deixar uma assinatura no espaçamento em período dos modos de gravidade dipolares.',
r'A força restauradora é a flutuabilidade. A altas ordens, o espaçamento em período é aproximadamente inverso a $\sqrt{\ell(\ell+1)}\int N\,dr/r$, com $N$ a frequência angular de Brunt–Väisälä na cavidade. O peso das regiões profundas difere do dos modos acústicos.',
r'Corremos o GYRE numa grelha inversa de 25 a 110~\uHz{}. Para os 11 modos de grau 1 e ordem −15 a −25 calculámos $P=1/\nu$. Ajustámos o declive de P com o módulo da ordem e medimos os extremos dos dez intervalos. Usámos frequências centrais.',
tab(['Modelo','Declive (s)','Mínimo (s)','Máximo (s)'],rows),
r'Os declives de M1 e M2 diferem em cerca de 18 s, os de M3 e M4 em menos de 4 s. São diferenças entre previsões teóricas. Sem identificação observacional destes modos e sem um teste de convergência específico, não se pode concluir que sejam detetáveis.',
'GYRE · spectra de M1 a M4, diretórios g_normal · modelos_base.csv, coluna periodgap')
a,b=plot(26,'a   Dipolos acústicos','b   Dipolos de gravidade')
z=result('nucleo');rows=[]
for k,ax,c in [('p',a,green),('g',b,violet)]:
    v=splitrows(z,kind=k);ax.plot(abs(v['n']),v['change_nHz'],color=c,marker='o')
    ax.set(xlabel='Módulo da ordem',ylabel='Variação (nHz)',xticks=abs(v['n'][::2]))
    rows.append([k,len(v),*[fmt(np.mean(v[f]),2) for f in ['rigid_nHz','step_nHz','change_nHz']],percent(v['weight'].mean())])
page(26,'Sensibilidade central','E se o núcleo rodasse duas vezes mais depressa?',
r'A mesma alteração da rotação abaixo de 0,08 raios solares deve deslocar muito mais os desdobramentos dos modos g do que os dos modos p.',
r'Em primeira ordem o desdobramento é uma integral da rotação ponderada pelo núcleo de sensibilidade do modo. Se duplicarmos a velocidade apenas numa região de um modelo inicialmente uniforme, o aumento relativo mede a fração desse peso na região alterada.',
r'Mantivemos fixa a estrutura de M1. Em cópias do perfil para o GYRE impusemos 430 nHz em toda a estrela ou 860 nHz no interior de $0{,}08R$ e 430 nHz fora. Comparámos desdobramentos siderais de grau 1 nas ordens 15–23 e −15 a −25. A tabela mostra médias e o peso relativo médio.',
tab(['Tipo','Modos','Uniforme (nHz)','Degrau (nHz)','Variação (nHz)','Peso'],rows),
r'O deslocamento acústico médio é muito inferior à dispersão de uma medição global de rotação com o GOLF. A resposta média é de 1,14 nHz nos modos p e de 88,14 nHz nos modos g. O degrau é uma experiência de sensibilidade em equilíbrio fixo. Não fizemos evoluir um núcleo rápido nem medimos a rotação central do Sol.',
'nucleo.csv · spectra/M1 · p_rigid, p_inner, g_rigid, g_inner · escalas verticais diferentes')
z=result('confusao'); q=result('acerto_conjunto')[0]
a,b=plot(27,'a   Escolha por perfil injetado','b   Acerto global em três hipóteses')
names=['M3','M4','uniform']
labs=['M3','M4','Constante']
matrix=np.array([[r[k] for k in names] for r in z])
a.grid(False); a.imshow(matrix,cmap=LinearSegmentedColormap.from_list('acc',[light,green]),vmin=0,vmax=125,aspect='auto')
a.set(xticks=range(3),xticklabels=labs,yticks=range(3),yticklabels=labs,xlabel='Escolhido',ylabel='Injetado')
for i in range(3):
    for j in range(3):
        a.text(j,i,str(matrix[i,j]),ha='center',va='center',color='white' if matrix[i,j]>=70 else navy)
b.axvline(100/3,c=grey,ls='--',label='Escolha ao acaso')
b.plot([100*q['lo'],100*q['hi']],[0,0],lw=3,c=blue);b.scatter(q['accuracy']*100,0,c=blue)
b.set(xlabel='Acertos (%)',yticks=[],xlim=(28,52),ylim=(-.5,.5));b.legend()
page(27,'Identificação da rotação','O ajuste distingue três perfis com a mesma média?',
'Ao permitir um desdobramento constante, o método pode confundi-lo com o de um modelo evolutivo. A semelhança deve ser testada com a mesma amplitude média.',
r'Se o desdobramento variar pouco de modo para modo, ajustar uma escala comum torna os perfis quase indistinguíveis. Um desdobramento constante é um controlo empírico. Mesmo uma estrela em rotação rígida pode ter desdobramentos diferentes devido à resposta de cada modo.',
r'Usámos 200 realizações de ruído. Em cada uma injetámos sucessivamente M3, M4 e um desdobramento constante e ajustámos as três alternativas, com escala livre. Escolhemos o menor custo. Para medir a incerteza de Monte Carlo reamostrámos os triplos completos 20 mil vezes, com reposição.',
tab(['Perfil injetado','Acertos em 200','Taxa','Escolha mais frequente'],[[labs[i],int(row[i]),percent(100*row[i]/200,1),labs[int(row.argmax())]] for i,row in enumerate(matrix)]),
f'O método identificou {np.trace(matrix)} dos 600 espectros, ou {percent(100*q["accuracy"],2)}. Os percentis 2,5 e 97,5 da taxa de acerto são {percent(100*q["lo"],2)} e {percent(100*q["hi"],2)}. A escolha equiprovável daria um terço em média. M4 só é identificado em {matrix[1,1]} dos 200 casos em que foi injetado. Estes testes medem a capacidade de classificação sob o ruído simulado e não identificam o mecanismo físico no Sol.',
'same_amplitude.csv · confusao.csv · acerto_conjunto.csv · semente de reamostragem 17122026')
z=result('intervalos_corrigidos'); summary=result('separacao_corrigida')
a,b=plot(28,'a   Antes da correção','b   Depois da correção')
for ax,col in [(a,'initial'),(b,'corrected')]:
    for k in K:
        t=splitrows(z,star=k);ln(ax,k,t['n'],t[col],marker='.')
    zero(ax);ax.set(xticks=range(15,23),xlabel='Ordem inferior',ylabel='Modelo − GOLF (μHz)',ylim=(-.8,1.8))
a.legend(ncol=2,loc='upper left',fontsize=7.6)
rows=[[s['star'],fmt(s['dnu_corrected']),fmt(s['offset']),fmt(s['rms_raw']),fmt(s['rms_corrected']),str(s['better'])+'/8'] for s in summary]
page(28,'Síntese acústica','A correção melhora também os intervalos radiais?',
'Uma correção calibrada apenas com dipolos deve reproduzir melhor os intervalos entre modos radiais se captar uma fase exterior comum aos dois graus.',
r'Um erro aditivo constante nas frequências desaparece nas diferenças. A alteração num intervalo mede a variação da correção entre ordens vizinhas. Uma média correta pode ainda ocultar erros de sinais opostos. Por isso comparamos também o RMS dos oito resíduos individuais.',
r'Aplicámos a correção de Ball e Gizon da hipótese 16 aos nove modos radiais reservados. Subtraímos os intervalos GOLF de ordens 15 a 23 e contámos quantos erros diminuíram em módulo. As quatro colunas numéricas estão em µHz. O desvio é relativo à média GOLF de '+fmt(summary[0]['dnu_observed'])+' µHz.',
tab(['Modelo','Média corrigida','Desvio','RMS inicial','RMS final','Melhorias'],rows),
f'Em M1, o excesso médio passa de {fmt(summary[0]["dnu_initial"]-summary[0]["dnu_observed"])} para {fmt(summary[0]["offset"])} µHz. Apenas o intervalo 17–18 piora em M1. O RMS diminuiu em {summary[0]["win"]} de 300 perturbações conjuntas de BiSON e GOLF. Os percentis 2,5 e 97,5 do desvio médio são {fmt(summary[0]["lo"])} e {fmt(summary[0]["hi"])} µHz. O som e as razões favorecem M1 face a M2. A escala de rotação favorece M4 face a M3 sem identificar o mecanismo de transporte.',
'intervalos_corrigidos.csv · separacao_corrigida.csv · modelos_base.csv · pares de física distintos, sem classificação conjunta dos quatro modelos')
