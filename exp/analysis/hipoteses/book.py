"""Portuguese hypothesis sheets. Build with XeLaTeX on a new output directory."""
from metrics import *
import shutil
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter,MaxNLocator
from matplotlib.colors import LinearSegmentedColormap

out=Path(sys.argv[2]).resolve()
out.mkdir(parents=True,exist_ok=False)
(out/'figuras').mkdir()
template = META/'report'
if (template/'main.tex').is_file():
    pre = (template/'main.tex').read_text().split(r'\hypersetup', 1)[0]
else:
    # The portable archive carries the exact preamble and fonts of this edition.
    template = META.parent/'caderno'
    pre = (template/'hipoteses.tex').read_text().split('\n'+r'\DeclareFontFamily{OMX}', 1)[0]
for f in [*template.glob('STIX*.ttf'),template/'LICENSE_STIX']:shutil.copy2(f,out/f.name)
T=out/'hipoteses.tex'
pre=pre.replace('margin=16.5mm,top=20mm,bottom=19mm','margin=19mm,top=19mm,bottom=19mm')
pre=pre.replace('11pt,a4paper','10pt,a4paper').replace('[portuges]','[portuguese]')
T.write_text(pre+r'''
\DeclareFontFamily{OMX}{lmex}{}
\DeclareFontShape{OMX}{lmex}{m}{n}{<->cmex10}{}
\DeclareMathSizes{9}{10}{7}{5}
\DeclareMathSizes{11.3}{10}{7}{5}
\definecolor{clay}{HTML}{AD4929}
\definecolor{pale}{HTML}{EAF4F2}
\definecolor{mist}{HTML}{F0F4F7}
\hypersetup{colorlinks=true,urlcolor=sea,linkcolor=sea,pdfauthor={Telmo Viana Vaz},pdftitle={Heliossismologia solar | Caderno de hipóteses}}
\pagestyle{empty}
\raggedbottom
\setlength\parindent{0pt}
\setlength\parskip{3pt}
\setlength\emergencystretch{1.7em}
\setlength\abovedisplayskip{4pt}
\setlength\belowdisplayskip{4pt}
\setlength\abovedisplayshortskip{3pt}
\setlength\belowdisplayshortskip{3pt}
\newcommand{\uHz}{\ensuremath{\mu\mathrm{Hz}}}
\newcommand{\dn}{\ensuremath{\Delta\nu}}
\newcommand{\dd}{\mathrm{d}}
\newcommand{\sect}[1]{\par\addvspace{9pt}{\color{sea}\fontsize{12}{14}\selectfont\bfseries #1}\par\nobreak}
\begin{document}
\color{ink}
\fontsize{11.3}{14.4}\selectfont
\newcommand{\coluna}[2]{\begin{minipage}[t]{0.478\linewidth}%
\setlength\emergencystretch{1.8em}\fontsize{11.3}{14.4}\selectfont
{\color{sea}\fontsize{12}{14}\selectfont\bfseries #1}\par\vspace{4pt}#2\par\end{minipage}}
''')
index=[]
def add(s):
    with T.open('a') as f:f.write(s+'\n')
def fmt(v,k=3):
    return f'{float(v):.{k}f}'.replace('.',',').replace('-','−')
def percent(v,k=2):return fmt(v,k)+r'\%'
def tab(labels,rows):
    n=len(labels)
    rules=r'\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}l'+'r'*(n-1)+r'@{}}'
    def row(l):
        assert len(l)==n
        return ' & '.join(str(v) for v in l)+r'\\'
    return ('\n'+r'{\fontsize{10}{12}\selectfont\renewcommand\arraystretch{1.31}\setlength\tabcolsep{3pt}'+rules+r'\toprule '+row(labels)+r'\midrule '+'\n'.join(row(t) for t in rows)+r'\bottomrule\end{tabular*}\par}'+'\n')
def page(no,area,title,hyp,theory,method,result,comment,src,graph=True):
    if graph:save()
    tag='%02d'%no
    index.append(dict(page=no,area=area,title=title,source=src))
    if len(index)>1:add(r'\clearpage')
    add(r'\pdfbookmark[1]{'+tag+'  '+title+r'}{p'+tag+'}')
    add(r'{\fontsize{10}{12}\selectfont\color{sea}\bfseries HELIOSSISMOLOGIA SOLAR\quad / \quad '+area.upper()+r'\hfill HIPÓTESE '+tag+r'}\par{\vskip 3pt\color{rulegray}\hrule height .65pt}\vspace{8pt}')
    add(r'{\fontsize{19}{22}\selectfont\bfseries '+title+r'\par}\vspace{4pt}')
    add(r'\begingroup\setlength\fboxsep{7pt}\colorbox{pale}{\parbox{\dimexpr\linewidth-14pt\relax}{\fontsize{10.95}{14}\selectfont '+hyp+r'}}\endgroup\par')
    add(r'\vskip 7pt\noindent\coluna{Fundamento físico}{'+theory+r'}\hfill\coluna{Método}{'+method+r'}\par')
    if graph:add(r'\vskip 13pt\noindent\includegraphics[width=\linewidth]{figuras/h'+tag+r'.pdf}\par')
    add(r'\sect{Resultados}'+result+r'\par\sect{Interpretação}'+comment+r'\par')
    add(r'\vfill{\color{rulegray}\hrule height .5pt}\vskip 3pt{\fontsize{9}{10.6}\selectfont\color{dim}'+src.replace('_',r'\_')+r'\par\vskip 2pt \textbf{Astrolab}\enspace ·\enspace Telmo Viana Vaz\enspace ·\enspace MESA r24.08.1 e GYRE 7.2.1\hfill 18 de dezembro de 2026\qquad \color{sea}\textbf{'+tag+r'}\par}')
def end():
    add(r'\end{document}')
    with (out/'indice.csv').open('x') as stream:
        w=csv.DictWriter(stream,fieldnames=index[0]);w.writeheader()
        def plain(s):
            return s.replace(r'\uHz','µHz').replace(r'\&','&').replace(r'\%','%')
        w.writerows([{**v, 'source':plain(v['source']), 'title':plain(v['title'])} for v in index])
navy='#183449';green='#00776D';red='#B34720';blue='#3761A1';sand='#9D6820';grey='#637A89';light='#D6E4E6';violet='#784C8E'
colors=dict(M1=green,M2=red,M3=blue,M4=violet)
plt.rcParams.update({'font.size':9,'axes.spines.right':False,'axes.spines.top':False,'axes.spines.left':False,
    'axes.edgecolor':'#A1B3BD','axes.labelcolor':navy,'text.color':navy,'xtick.color':navy,'ytick.color':navy,
    'axes.grid':True,'axes.grid.axis':'y','grid.color':'#D8E1E7','grid.linewidth':.6,'axes.axisbelow':True,
    'axes.titlelocation':'left','axes.titlepad':8,'axes.titlesize':10.2,'axes.titleweight':'bold',
    'legend.frameon':False,'legend.fontsize':8.3,'legend.columnspacing':.85,'legend.handlelength':1.45,'legend.handletextpad':.4,
    'lines.linewidth':1.65,'lines.markersize':4.5,'pdf.fonttype':42,'xtick.major.size':2,'ytick.major.size':0})
def comma(x,_):return f'{x:g}'.replace('.',',').replace('-','−')
def plot(no,t1,t2=None,height=2.9):
    global fig,number
    number=no
    fig,ax=plt.subplots(1,1+int(t2 is not None),figsize=(6.76,height),layout='constrained')
    fig.set_constrained_layout_pads(w_pad=.05,h_pad=.055,wspace=.04,hspace=.025)
    for a,t in zip(np.atleast_1d(ax),[t1,t2]):
        a.set_title(t)
        a.xaxis.set_major_formatter(FuncFormatter(comma))
        a.yaxis.set_major_formatter(FuncFormatter(comma))
        a.yaxis.set_major_locator(MaxNLocator(5))
        a.xaxis.set_major_locator(MaxNLocator(6))
    return ax
def save():
    fig.savefig(out/'figuras'/('h%02d.pdf'%number),metadata={'CreationDate':None})
    plt.close(fig)
def zero(a):a.axhline(0,c=grey,lw=.8,ls='--')
def ln(a,k,x,y,**kw):
    a.plot(x,y,label=k,c=colors[k],ls='-' if k in ['M1','M3'] else '--',**kw)
def bar(a,labs,y,cs,hor=False):
    xx=np.arange(len(y))
    if hor:
        a.barh(xx,y,color=cs,height=.58);a.set_yticks(xx,labs);a.invert_yaxis()
    else:
        a.bar(xx,y,color=cs,width=.58);a.set_xticks(xx,labs)
def keyed(stem,key='star'):
    return {r[key]:r for r in read(Q/(stem+'.csv'))}
def result(stem):return read(Q/(stem+'.csv'))
def source_table(stem):return read(O/(stem+'.csv'))
def splitrows(z,**where):
    for k,v in where.items():z=z[z[k]==v]
    return z
def subset(z,**kw):
    v=splitrows(z,**kw)
    assert len(v)==1
    return v[0]
def load_models(kind='base'):return keyed('modelos_'+kind)
def field(r,name):return np.array([r[k][name] for k in K])
def vals(rows,cols):return [[k]+[fmt(rows[k][c],j) for c,j in cols] for k in rows]
def code(s):return r'\texttt{'+s.replace('_',r'\_')+'}'
def label(x):
    return {'M1':'M1 · GS98','M2':'M2 · AGSS09','M3':'M3 · rotação','M4':'M4 · Spruit–Tayler'}[x]
n=np.arange(15,24)
co=[colors[k] for k in K]
eq=np.array([i[0] for i in keys]);degree=np.array([i[1] for i in keys])
fit0=np.load(O/'parameters.npz')['cut4']
real_mc=source_table('mc')
md=real_mc[real_mc['input']>0]
null=real_mc[real_mc['input']==0]
fixed=keyed('mascaras','name')

