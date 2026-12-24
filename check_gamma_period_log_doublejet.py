"""Check both blocks of simultaneous congruences by finite-field rank."""
from math import comb
from fractions import Fraction as Q
from flint import nmod_mat
from check_gamma_period_log_explift import powers
from check_gamma_period_log_allpowers import mod


def check(m,k):
    h=[Q(0)]
    for i in range(1,2*m+1):
        h.append(h[-1]+Q(1,i))
    for p,q in powers(m):
        if q<k:
            cols=[(j,1) for j in range(m//2-k,m-k+1)]
        else:
            r=max(2,m//q)
            cols=[(s-i,2 if s==2*q and p==2 else 1)
                  for s in [(r-1)*q,r*q] for i in range(1,k+1)]
        rows=[]
        for i in range(k):
            r=k-i
            vals=[Q(e*q,r*comb(j+r,r)) for j,e in cols]
            rows.append([mod(x,p) for x in vals])
            rows.append([mod(q*x*(h[r-1]-h[j]-h[i]),p)
                         for x,(j,e) in zip(vals,cols)])
        assert nmod_mat(rows,p).rank()==2*k,(m,k,p)


if __name__=='__main__':
    for m in [25,49,64,100,125,127,128,200,243,256,300,512]:
        check(m,m//25)
        check(m,m//10)
        print(m,'passed',flush=True)
