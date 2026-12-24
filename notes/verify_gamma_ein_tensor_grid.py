from math import comb,prod
from sympy import prevprime,factorint
from itertools import product
from flint import fmpz_mat

def verify(L,d):
    p=int(prevprime(L+2))
    rows=[]
    v=lambda n:[comb(n,j) for j in range(L+1)]
    for n in range(2,p**(d+1)+1):
        f=factorint(n)
        m=sum(f.values())
        if m<=d:
            continue
        row=v(n)
        # Binomial inversion of the multiplicative Newton basis.
        for beta in product(*(range(min(e,d)+1) for e in f.values())):
            k=sum(beta)
            if k>d:
                continue
            u=prod(q**b for q,b in zip(f,beta))
            coef=prod(comb(e,b) for e,b in zip(f.values(),beta))
            c=coef*(-1)**(d-k)*comb(m-k-1,d-k)
            row=[a-c*b for a,b in zip(row,v(int(u)))]
        rows.append(row[1:])
        if len(rows)>L+50:
            rows=fmpz_mat(rows).hnf().tolist()[:L]
    h=fmpz_mat(rows).hnf().tolist()[:L]
    return len(h)==L and abs(fmpz_mat(h).det())==1
for d,N in [(1,16),(2,16),(3,9)]:
    print(d,'exceptions',[l for l in range(1,N+1) if not verify(l,d)])
