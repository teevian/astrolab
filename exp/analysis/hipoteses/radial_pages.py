"""Concluding tests on the eight radial intervals, computed by radial.py."""
from book import *

radius = result('escala_raio')
runs = [('base', 'Base'), ('malha', 'Malha fina'), ('tempo', 'Passo curto')]
a, b = plot(32, 'a   Separação calculada', 'b   À mesma densidade média', height=2.72)
for ax, name in [(a, 'shift_nHz'), (b, 'scaled_shift_nHz')]:
    for j, (run, lab) in enumerate(runs[1:]):
        sub = splitrows(radius, run=run)
        ax.bar(np.arange(4) + (j-.5)*.34, sub[name], .34, label=lab, color=[blue,green][j])
    zero(ax)
    ax.set(xticks=range(4), xticklabels=K, ylabel='Variação face à base (nHz)')
a.set_ylim(-37, 76)
a.legend(ncol=2, loc='upper center')
b.set_ylim(-8, 8)
rows = []
for k in K:
    values = [subset(radius, run=run, star=k) for run, _ in runs[1:]]
    rows.append([k] + [fmt(v[name], 2) for v in values for name in ('shift_nHz','scaled_shift_nHz')])
worst = max(abs(radius['scaled_shift_nHz']))
outside = sum(subset(radius, run=run, star=k)['outside'] > 0
              for run, _ in runs[1:] for k in K[:2])
assert outside == 4 and all(subset(radius, run=run, star=k)['outside'] >= 2
                            for run, _ in runs[1:] for k in K[:2])
page(32, 'Controlo numérico', 'O raio explica a sensibilidade à resolução?',
     'Se a resolução alterar sobretudo o raio, a grande separação deve variar muito menos quando comparamos as estruturas à mesma densidade média.',
     r'A massa é a mesma nas doze evoluções. Pela relação de homologia da hipótese 13, uma pequena variação relativa do raio induz na separação uma variação de sinal oposto e cerca de uma vez e meia maior. O efeito pode exceder a incerteza observacional mesmo quando os raios são muito próximos.',
     r'Para cada modelo subtraímos à separação de cada controlo a do cálculo de base. Repetimos a diferença depois de multiplicar cada separação por $(R/R_\odot)^{3/2}$. Em M1 e M2 verificámos também as tolerâncias originais de $L$, $R$ e $Z/X$. A tabela dá as variações em nHz. Os painéis usam escalas diferentes.',
     tab(['Modelo','Malha','Malha à mesma escala','Passo','Passo à mesma escala'], rows),
     f'Em M1, a alteração de {rows[0][1]} nHz com a malha fina passa a {rows[0][2]} nHz. Nos oito controlos, o maior desvio em módulo após esta transformação é {fmt(worst,2)} nHz. Nos {outside} controlos de M1 e M2, pelo menos dois dos três alvos ficam fora da tolerância. A variação da separação acompanha em grande parte a do raio. Para isolar o efeito da resolução após calibração seria preciso reajustar cada estrutura.',
     'escala_raio.csv · históricos MESA e frequências GYRE · limites de calibração em calibration.py')

pattern = result('padrao_radial')
base = splitrows(pattern, run='base', band='12-25')
a, b = plot(33, 'a   Erro médio dos intervalos', 'b   RMS depois de retirar a média', height=2.72)
for ax, fieldname in ((a, 'offset'), (b, 'centred')):
    for j, (suffix, lab) in enumerate([('raw', 'Original'), ('bg', 'Corrigido')]):
        ax.bar(np.arange(4) + (j-.5)*.34, base[fieldname+'_'+suffix], .34,
               color=[grey, green][j], label=lab)
    ax.set(xticks=range(4), xticklabels=K, ylabel='Erro (μHz)')
zero(a)
a.set_ylim(-.12, 1.12)
a.legend(ncol=2, loc='upper center')
b.set_ylim(0, .4)
rows = [[v['star'], fmt(v['centred_raw']), fmt(v['centred_bg']),
         percent(100*v['fraction_mean'],1), str(v['improved'])+'/'+str(v['trials'])] for v in base]
page(33, 'Síntese acústica', 'A correção melhora apenas a média?',
     'Se a correção somar a mesma quantidade a cada intervalo, a média muda mas o padrão dos desvios em torno dela mantém-se.',
     r'Seja $e_n$ a separação prevista menos a observada no intervalo que começa na ordem $n$. Ao subtrair a média dos oito erros, isolamos a variação com a ordem. O seu RMS, $S$, satisfaz $S^2=\langle e_n^2\rangle-\langle e_n\rangle^2$. Esta identidade separa as duas contribuições para o erro quadrático médio.',
     r'Retomámos os oito intervalos da hipótese 28. Calculámos $S$ em µHz antes e depois da correção. A coluna «Média» indica a fração da redução do erro quadrático médio que se deve à diminuição de $\langle e_n\rangle^2$. A última coluna conta as simulações em que $S$ diminuiu com a correção.',
     tab(['Modelo', 'S original (µHz)', 'S corrigido (µHz)', 'Média', 'S diminuiu'], rows),
     f'Em M1, a redução do erro médio explica {rows[0][3]} do ganho. Mesmo depois de retirar a média, o erro desce de {rows[0][1]} para {rows[0][2]} µHz nas observações. Em M4, a média explica {rows[3][3]} do ganho. A separação média corrigida de M4 fica a apenas {fmt(abs(base[3]["offset_bg"]))} µHz da observada, embora o erro na variação entre ordens ainda seja de {rows[3][2]} µHz.',
     'padrao_radial.csv · intervalos_corrigidos.csv · 14 dipolos BiSON no ajuste e nove modos radiais GOLF no teste')

contrast = result('contraste_radial')
a, b = plot(34, 'a   Dipolos de ordem 12 a 25', 'b   Dipolos de ordem 14 a 23', height=2.5)
rows = []
for ax, band in [(a, '12-25'), (b, '14-23')]:
    ax.grid(False)
    ax.axvline(0, color=grey, lw=1, ls='--')
    for j, (run, lab) in enumerate(runs):
        v = subset(contrast, band=band, run=run)
        ax.plot([v['low'], v['high']], [j,j], c=blue, lw=2.8, solid_capstyle='round')
        ax.scatter(v['difference'], j, color=navy, edgecolor='white', linewidth=.7, zorder=3, s=35)
    ax.set(yticks=range(3), yticklabels=[l for _,l in runs], ylim=(2.55,-.55),
           xticks=[-.20,-.15,-.10,-.05,0,.05], xlim=(-.21,.06), xlabel='S de M1 − S de M2 (μHz)')
for run, lab in runs:
    row = [lab]
    for band in ['12-25','14-23']:
        v = subset(contrast, run=run, band=band)
        row.extend([fmt(v['difference']), str(v['M1_better'])+'/'+str(v['trials'])])
    rows.append(row)
page(34, 'Síntese acústica', 'O padrão dos intervalos distingue as misturas?',
     'Se a vantagem de M1 no padrão radial for robusta, deverá persistir ao variar a resolução e a banda usada para estimar a correção de superfície.',
     r'Comparamos o RMS centrado $S$ da hipótese 33. A diferença $S_{\rm M1}-S_{\rm M2}$ é negativa quando M1 descreve melhor a variação entre ordens. O erro de cada centro interior afeta os dois intervalos adjacentes em sentidos opostos. Mantemos por isso os nove centros juntos.',
     r'Em cada resolução ajustámos a correção aos dipolos BiSON de duas bandas. Usámos os mesmos 300 vetores de erro GOLF e as mesmas perturbações gaussianas dos dipolos comuns. Os pontos representam as diferenças observadas em µHz. As barras vão do percentil 2,5 ao 97,5 das diferenças simuladas.',
     tab(['Evolução','Diferença 12–25','M1 melhor','Diferença 14–23','M1 melhor'], rows),
     'M1 descreve melhor o padrão observado nas seis comparações. Na banda 12–25, o intervalo simulado inclui zero com malha fina e com passo curto. Na banda 14–23, fica abaixo de zero nos três casos. A escolha de M1 pelo perfil do som mantém-se nas três resoluções. As oito separações centradas reforçam essa escolha, mas a força da distinção depende dos dipolos usados na correção. As seis comparações partilham as mesmas observações.',
     'contraste_radial.csv · ensaios_radiais.csv · radial.py · incerteza condicional ao ajuste e aos erros publicados pelo BiSON')
