"""New pages. Read only completed calculations."""
from book import *
M=load_models()
comp={k:load_models(k) for k in ['base','malha','tempo']}
def primary(z,k,j):return subset(z,channel=1,mask='cut4',single=1,free=j,template=k)
def diff(z,j):return primary(z,'M3',j)['nll']-primary(z,'M4',j)['nll']
labels=['Base','Malha fina','Passo curto']
a,b=plot(28,'a   Velocidade do som','b   Razão de separações')
rows=[]
for ax,v,mul,yl in [(a,'rms_c',1,'RMS relativo (%)'),(b,'golf02',1000,'RMS de r₀₂ × 1000')]:
    for k in K[:2]:
        ln(ax,k,range(3),[t[k][v]*mul for t in comp.values()],marker='o')
    ax.set(xticks=range(3),xticklabels=labels,ylabel=yl,xlim=(-.28,2.28))
    ax.legend(ncol=2,loc='center')
for lab,t in zip(labels,comp.values()):
    rows.append([lab]+[fmt(t[k][v]*mul,4 if mul==1 else 3) for v,mul in [('rms_c',1),('golf02',1000),('bg27',1)] for k in K[:2]])
def comparisons(v):
    return sum(t['M1'][v]<t['M2'][v] for t in comp.values())
decisions=sum(comparisons(v) for v in ['rms_c','golf02','bg27'])
page(28,'Controlo numérico','A resolução altera a escolha da mistura?',
'Se o contraste estrutural entre M1 e M2 for robusto, a ordenação dos dois modelos deve manter-se quando alteramos em separado a malha espacial e o limite do passo temporal.',
r'O MESA resolve a evolução numa malha adaptativa. Uma zona com gradientes fortes pode ficar mal representada mesmo que o raio final esteja correto. A difusão também depende da história temporal. Comparamos o som em 37 raios, $r_{02}$ em sete ordens e as frequências corrigidas dos 27 modos reservados.',
r'Repetimos M1 e M2 sem recalibração. Primeiro baixámos o coeficiente da malha de 1 para 0,70. Depois, com a malha original, reduzimos o teto temporal de 100 para 50 milhões de anos. Em cada estrutura repetimos o GYRE e o ajuste aos dipolos BiSON. A tabela apresenta RMS. Em cada par de colunas lê-se M1 e depois M2.',
tab(['Evolução','Som 1 (\%)','Som 2 (\%)',r'$10^3r_{02}$ 1',r'$10^3r_{02}$ 2','BG 1 (µHz)','BG 2 (µHz)'],rows),
f'M1 tem o menor erro em {decisions} das nove comparações. O contraste no som entre M2 e M1 varia de {fmt(min(t["M2"]["rms_c"]-t["M1"]["rms_c"] for t in comp.values()))} a {fmt(max(t["M2"]["rms_c"]-t["M1"]["rms_c"] for t in comp.values()))} pontos percentuais. Os mesmos dados solares entram em todos os testes. O exercício mede estabilidade numérica dentro das escolhas testadas e não fornece nove observações independentes.',
'modelos_base.csv · modelos_malha.csv · modelos_tempo.csv · BG representa a correção de Ball e Gizon')
a,b=plot(29,'a   Passo máximo efetivo','b   Desdobramento médio previsto')
for i,(kind,tag) in enumerate([('base','Base'),('tempo','Passo curto')]):
    a.bar(np.arange(4)+(i-.5)*.33,[comp[kind][k]['dtmax_Myr'] for k in K],.33,label=tag,color=[grey,green][i])
a.set(xticks=range(4),xticklabels=K,ylabel='Milhões de anos');a.legend()
for k in K[2:]:
    ln(b,k,[0,1],[comp[j][k]['smean'] for j in ['base','tempo']],marker='o')
b.axhline(fit0[-1]*1000,c=grey,ls=':',label='GOLF')
b.set(xticks=[0,1],xticklabels=['25','12,5'],xlabel='Teto temporal (milhões de anos)',ylabel='Média sinódica (nHz)',xlim=(-.3,1.3));b.legend(ncol=3,loc='center')
rows=[]
for k in K:
    t,v=[comp[j][k] for j in ['base','tempo']]
    rows.append([k,str(t['steps']),str(v['steps']),fmt(v['Dnu']-t['Dnu'],5),fmt(v['rms_c']-t['rms_c'],5),
                 fmt(v['smean']-t['smean'],2) if k in K[2:] else '—'])
rc=result('rotation_tempo')
delta=max(abs(t['Dnu']-M[k]['Dnu']) for k,t in comp['tempo'].items())
page(29,'Controlo numérico','O passo temporal afeta a inferência sobre a rotação?',
'Uma mudança do passo pode alterar a rotação acumulada ao longo de milhares de milhões de anos, mesmo quando as frequências acústicas variam pouco.',
r'O vento retira momento angular ao envelope. A cada passo o modelo redistribui momento angular entre camadas e atualiza o binário do vento. Pequenas diferenças ao longo desta sequência podem acumular-se. Um limite ao passo não fixa a duração de todos os passos.',
r'Reduzimos o teto temporal para metade, mantendo a malha de base. Medimos os intervalos entre registos de idade consecutivos. A tabela dá o número de registos e a mudança face à base na separação radial, no RMS do som em pontos percentuais e no desdobramento médio dos 27 modos não radiais.',
tab(['Modelo','Base','Passo curto',r'$\delta\Delta\nu$ (µHz)','Som (p.p.)','Rotação (nHz)'],rows),
f'A maior alteração em módulo da separação radial é {fmt(delta,5)} µHz. No ajuste GOLF principal, o custo de M3 menos o de M4 com o teto reduzido é {fmt(diff(rc,0),3)} a escala fixa e {fmt(diff(rc,1),3)} a escala livre. Um valor positivo favorece M4. A variação do custo com a escala é decisiva para interpretar a comparação. Os controlos usam uma thread e a base usa duas.',
'LOGS/history.data · modelos_tempo.csv · rotation_tempo.csv · C1–PM2 com máscara e largura comum por par')
z=result('confusao'); q=result('acerto_conjunto')[0]
a,b=plot(30,'a   Escolha por perfil injetado','b   Acerto global em três hipóteses')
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
page(30,'Identificação da rotação','Uma terceira hipótese muda a identificação?',
'Ao permitir um desdobramento constante, o método pode confundi-lo com o de um modelo evolutivo. A semelhança deve ser testada com a mesma amplitude média.',
r'Se o desdobramento variar pouco de modo para modo, ajustar uma escala comum torna os perfis quase indistinguíveis. Um desdobramento constante é um controlo empírico. Mesmo uma estrela em rotação rígida pode ter desdobramentos diferentes devido à resposta de cada modo.',
r'Usámos 200 realizações de ruído. Em cada uma injetámos sucessivamente M3, M4 e um desdobramento constante e ajustámos as três alternativas, com escala livre. Escolhemos o menor custo. Para medir a incerteza de Monte Carlo reamostrámos os triplos completos 20 mil vezes, com reposição.',
tab(['Perfil injetado','Acertos em 200','Taxa','Escolha mais frequente'],[[labs[i],int(row[i]),percent(100*row[i]/200,1),labs[int(row.argmax())]] for i,row in enumerate(matrix)]),
f'O método identificou {np.trace(matrix)} dos 600 espectros, ou {percent(100*q["accuracy"],2)}. Os percentis 2,5 e 97,5 da taxa de acerto são {percent(100*q["lo"],2)} e {percent(100*q["hi"],2)}. A escolha equiprovável daria um terço em média. O desempenho global esconde diferenças por perfil. Estes testes medem a capacidade de classificação sob o ruído simulado e não identificam o mecanismo físico no Sol.',
'same_amplitude.csv · confusao.csv · acerto_conjunto.csv · semente de reamostragem 17122026')
z=result('intervalos_corrigidos'); summary=result('separacao_corrigida')
a,b=plot(31,'a   Antes da correção','b   Depois da correção')
for ax,col in [(a,'initial'),(b,'corrected')]:
    for k in K:
        t=splitrows(z,star=k);ln(ax,k,t['n'],t[col],marker='.')
    zero(ax);ax.set(xticks=range(15,23),xlabel='Ordem inferior',ylabel='Modelo − GOLF (μHz)',ylim=(-.8,1.8))
a.legend(ncol=2,loc='upper left',fontsize=7.6)
rows=[[s['star'],fmt(s['dnu_corrected']),fmt(s['offset']),fmt(s['rms_raw']),fmt(s['rms_corrected']),str(s['better'])+'/8'] for s in summary]
page(31,'Síntese acústica','A correção melhora também os intervalos radiais?',
'Uma correção calibrada apenas com dipolos deve reproduzir melhor os intervalos entre modos radiais se captar uma fase exterior comum aos dois graus.',
r'Um erro aditivo constante nas frequências desaparece nas diferenças. A alteração num intervalo mede a variação da correção entre ordens vizinhas. Uma média correta pode ainda ocultar erros de sinais opostos. Por isso comparamos também o RMS dos oito resíduos individuais.',
r'Aplicámos a correção de Ball e Gizon da hipótese 16 aos nove modos radiais reservados. Subtraímos os intervalos GOLF de ordens 15 a 23 e contámos quantos erros diminuíram em módulo. As quatro colunas numéricas estão em µHz. O desvio é relativo à média GOLF de '+fmt(summary[0]['dnu_observed'])+' µHz.',
tab(['Modelo','Média corrigida','Desvio','RMS inicial','RMS final','Melhorias'],rows),
f'Em M1, o excesso médio passa de {fmt(summary[0]["dnu_initial"]-summary[0]["dnu_observed"])} para {fmt(summary[0]["offset"])} µHz. A melhoria do RMS em M1 ocorreu em {summary[0]["win"]} de 300 perturbações conjuntas de BiSON e GOLF. A calibração com dipolos aproxima os intervalos, mas subsistem resíduos por ordem. O som e as razões favorecem M1 face a M2. A escala de rotação favorece M4 face a M3 sem identificar o mecanismo de transporte.',
'intervalos_corrigidos.csv · separacao_corrigida.csv · modelos_base.csv · pares de física distintos, sem classificação conjunta dos quatro modelos')
