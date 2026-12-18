"""New pages. Read only completed calculations."""
from book import *
M=load_models()
comp={k:load_models(k) for k in ['base','malha','tempo']}
def primary(z,k,j):return subset(z,channel=1,mask='cut4',single=1,free=j,template=k)
def diff(z,j):return primary(z,'M3',j)['nll']-primary(z,'M4',j)['nll']
labels=['Base','Malha fina','Passo curto']
R=K[2:]
w=result('rotation_malha')
a,b=plot(29,'a   Velocidade prevista','b   Diferença de custo com escala livre')
z=result('rotation_base')
for k in R:ln(a,k,[0,1],[primary(t,k,0)['synodic_nHz'] for t in (z,w)],marker='o')
a.legend(ncol=2);a.set(xticks=[0,1],xticklabels=['0,75','0,55'],xlim=(-.28,1.28),ylim=(380,650),xlabel='Coeficiente de malha',ylabel='Média (nHz)')
bar(b,['0,75','0,55'],[diff(z,1),diff(w,1)],[grey,blue]);b.set(xlabel='Coeficiente de malha',ylabel='Custo M3 − custo M4')
page(29,'Controlo numérico','Refinar a malha muda a preferência por M4?',
r'Se a escolha depender sobretudo da velocidade global, o ganho de M4 deverá voltar a desaparecer quando ajustarmos a amplitude numa segunda malha.',
r'A malha espacial e os passos de evolução do MESA condicionam os gradientes da estrutura. A pesquisa de raízes do GYRE introduz uma questão separada. Reencontrar a mesma frequência numa estrutura fixa não prova convergência da evolução.',
r'Repetimos a pesquisa acústica dos quatro modelos entre 1550 e 4100~\uHz{} com 1000 pontos. Nos 36 modos comuns por estrela o maior desvio face à pesquisa nativa foi inferior a $2\times10^{-12}$~\uHz{}. Para M3 e M4 reduzimos o coeficiente de malha de 0,75 para 0,55 com teto de 25 milhões de anos por passo, passando de duas threads para uma.',
tab(['Malha','M3 (nHz)','M4 (nHz)','Custo fixo¹','Custo livre¹'],[[l]+[fmt(primary(t,k,0)['synodic_nHz'],2) for k in R]+[fmt(diff(t,j)) for j in [0,1]] for l,t in [('0,75',z),('0,55',w)]]),
f'A média de M4 diminui {fmt(primary(z,"M4",0)["synodic_nHz"]-primary(w,"M4",0)["synodic_nHz"],2)} nHz. Em ambas as malhas M4 ajusta melhor os dados com a amplitude prevista, enquanto M3 tem uma vantagem pequena quando se ajusta a escala. Mudar a resolução preserva esta diferença de interpretação. Duas malhas e a mudança simultânea de paralelismo não permitem determinar uma ordem de convergência.',
'¹ Diferença M3 menos M4 no ajuste principal · rotation_base.csv · rotation_malha.csv · modelos_base.csv · refine.py')

a,b=plot(30,'a   Velocidade do som','b   Razão de separações')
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
page(30,'Controlo numérico','A resolução altera a escolha da mistura?',
'Se o contraste estrutural entre M1 e M2 for robusto, a ordenação dos dois modelos deve manter-se quando alteramos em separado a malha espacial e o limite do passo temporal.',
r'O MESA resolve a evolução numa malha adaptativa. Uma zona com gradientes fortes pode ficar mal representada mesmo que o raio final esteja correto. A difusão também depende da história temporal. Comparamos o som em 37 raios, $r_{02}$ em sete ordens e as frequências corrigidas dos 27 modos reservados.',
r'Repetimos M1 e M2 sem recalibração. Primeiro baixámos o coeficiente da malha de 1 para 0,70. Depois, com a malha original, reduzimos o teto temporal de 100 para 50 milhões de anos. Em cada estrutura repetimos o GYRE e o ajuste aos dipolos BiSON. A tabela apresenta RMS. Em cada par de colunas lê-se M1 e depois M2.',
tab(['Evolução','Som M1 (\%)','Som M2 (\%)',r'$10^3r_{02}$ M1',r'$10^3r_{02}$ M2','BG M1 (µHz)','BG M2 (µHz)'],rows),
f'M1 apresenta o menor erro em {decisions} de 9 comparações. O contraste no som entre M2 e M1 varia de {fmt(min(t["M2"]["rms_c"]-t["M1"]["rms_c"] for t in comp.values()))} a {fmt(max(t["M2"]["rms_c"]-t["M1"]["rms_c"] for t in comp.values()))} pontos percentuais. A malha fina altera a grande separação de M1 em {fmt(comp["malha"]["M1"]["Dnu"]-M["M1"]["Dnu"])} µHz. Os nove testes partilham dados solares. Na hipótese 32 verificamos quanto desta variação acompanha o raio.',
'modelos_base.csv · modelos_malha.csv · modelos_tempo.csv · BG representa a correção de Ball e Gizon')
a,b=plot(31,'a   Maior intervalo entre registos','b   Desdobramento médio previsto')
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
page(31,'Controlo numérico','O passo temporal afeta a inferência sobre a rotação?',
'Uma mudança do passo pode alterar a rotação acumulada ao longo de milhares de milhões de anos, mesmo quando as frequências acústicas variam pouco.',
r'O vento retira momento angular ao envelope. A cada passo o modelo redistribui momento angular entre camadas e atualiza o binário do vento. Pequenas diferenças ao longo desta sequência podem acumular-se. Um limite ao passo não fixa a duração de todos os passos.',
r'Reduzimos o teto temporal para metade, mantendo a malha de base. Medimos os intervalos entre registos de idade consecutivos. A tabela dá o número de registos e a mudança face à base na separação radial, no RMS do som em pontos percentuais e no desdobramento médio dos 27 modos não radiais.',
tab(['Modelo','Base','Passo curto',r'$\delta\Delta\nu$ (µHz)','Som (p.p.)','Rotação (nHz)'],rows),
f'A separação radial varia até {fmt(delta,5)} µHz, acima dos 0,015 µHz de dispersão estatística do GOLF. No ajuste GOLF principal, o custo de M3 menos o de M4 com o teto reduzido é {fmt(diff(rc,0),3)} a escala fixa e {fmt(diff(rc,1),3)} a escala livre. M4 prevê melhor a velocidade média. A forma do perfil continua mal determinada. Tal como no teste de malha, passámos de duas threads para uma. Estes desvios dão uma medida de sensibilidade, sem estabelecer convergência.',
'LOGS/history.data · modelos_tempo.csv · rotation_tempo.csv · C1–PM2 com máscara e largura comum por par')
