from pathlib import Path
import matplotlib
matplotlib.use('Agg')
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
import re,sys
D=Path(sys.argv[1])
p=D/'hipoteses.tex'
pre,body=p.read_text().split(r'\begin{document}')
matplotlib.rcParams['mathtext.fontset']='stix'
(D/'eq').mkdir()
eq={}
def repl(m):
    v=m.group().replace(r'\dn',r'\Delta\nu').replace(r'\dd ',r'\mathrm{d}').replace(r'\|',r'\Vert ')
    if v not in eq:
        name='eq/q%d.pdf'%len(eq)
        dp=math_to_image(v,D/name,prop=FontProperties(size=11),format='pdf',color='#182F44')
        eq[v]=r'\raisebox{-%.2fbp}{\includegraphics{%s}}'%(dp,name)
    return eq[v]
body=body.replace(r'\uHz','µHz')
body=re.sub(r'\$[^$]*\$',repl,body).replace(r'\dn','Δν')
(D/'caderno.tex').write_text(pre+r'\begin{document}'+body)

