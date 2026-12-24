from math import comb
from fractions import Fraction as F
from sympy import primerange
def valuation(q,p):
    if not q:
        return float('inf')
    a,b=q.numerator,q.denominator
    t=0
    while a%p==0:
        a//=p
        t+=1
    while b%p==0:
        b//=p
        t-=1
    return t
bound=600
H=[F(0)]
for j in range(1,bound+2):
    H.append(H[-1]+F(1,j))
P=[F(1),F(5,4)]
Q=[1,2]
for k in range(1,bound):
    P.append(2*(k+1)*P[k]-k*k*P[k-1]+F(1,(k+2)**2))
    Q.append(2*(k+1)*Q[k]-k*k*Q[k-1])
unmodified=[p-F(1,(j+1)**2) for j,p in enumerate(P)]
total,edge,excluded=0,0,0
for n in range(1,bound+1):
    N=n+1
    c,b=unmodified[1]-unmodified[0],Q[1]-Q[0]
    unmodified=[y-x for x,y in zip(unmodified,unmodified[1:])]
    Q=[y-x for x,y in zip(Q,Q[1:])]
    for p in primerange(2,26):
        t,r=divmod(N,p*p)
        if not 1<=t<p:
            continue
        if r<=p:
            edge+=1
            continue
        if valuation(H[t],p)>0:
            excluded+=1
            continue
        assert valuation(c,p)>=-1
        for lam in [F(1),F(17,31),F(n*n+3,2*n+1)]:
            if valuation(lam,p):
                continue
            ratio=(c+lam*(-1)**n*H[N]/N)/b
            assert valuation(ratio,p)==-2-valuation(N,p)-valuation(b,p)
            total+=1
print(total,edge,excluded)
