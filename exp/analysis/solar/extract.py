"""Recover the published BiSON frequencies (microHz) with a check against the quiet catalogue."""
import re,csv,sys
from pathlib import Path
from pypdf import PdfReader
sun=Path('meta/baseres/sun')
p=PdfReader(sun/'artigos/Broomhall2009.pdf')
raw,mid=p.pages[3].extract_text().split('Table 2.')
quiet=p.pages[4].extract_text().split('Table 3.')[1]
def extract(part):
    values={}
    for line in part.splitlines():
        if not re.match(r'^(1[2-9]|2[0-5]) ',line): continue
        row=re.findall(r'(\d{3,4}\.\d+)\s*±\s*(0\.\d+)',line)
        assert len(row)>=4,line
        for ell,(nu,err) in enumerate(row[:4]):
            values[int(line.split()[0]),ell]=(float(nu),float(err))
    assert len(values)==56
    return values
r,i,q=map(extract,[raw,mid,quiet])
for line in (sun/'dados/BiSON_Broomhall2009_quiet.txt').read_text().splitlines():
    if not line.strip() or line.startswith('#'):continue
    n,l,v,e=line.split()
    key=int(n),int(l)
    if key in q:assert q[key]==(float(v),float(e)),line
with (Path(sys.argv[1])/'bison.csv').open('x') as out:
    w=csv.writer(out)
    w.writerow(['n','l','raw','sraw','mid','smid','quiet','squiet'])
    for k in sorted(q):w.writerow([*k,*r[k],*i[k],*q[k]])
