"""Certify absence of one-coordinate Dirichlet collisions over full blocks."""
from flint import arb,ctx,fmpz
from verify_gamma_million import reduce_pair
from sys import argv

def check(x,lo,hi,mult):
    m=mult*hi+12
    s=fmpz(1)<<(2*m+256)
    h=(x*s).floor().unique_fmpz()
    assert h is not None
    pair=reduce_pair(s,h,m+24)
    rows=[]
    for a,b in (pair[:2],pair[2:]):
        rows.append((-a,b) if b>0 else (a,-b))
    rows.sort(key=lambda ab:ab[0]*s-ab[1]*h)
    (a,b),(c,d)=rows
    assert b>0 and d>0 and b*c-a*d==1
    assert b+d>2160*(fmpz(1)<<(mult*hi))
    assert min(b*h-a*s,c*s-d*(h+1))*(fmpz(1)<<(6*lo))>s
    return (b+d).bit_length()

limit=int(argv[1]) if len(argv)>1 else 50000
ctx.prec=8*limit+480
g=arb.const_euler()
l=arb(2).log()
lo=64
while lo<=limit:
    hi=min(limit,lo*5//4)
    print(lo,hi,check(g,lo,hi,3),check(l,lo,hi,4),flush=True)
    lo=hi+1
