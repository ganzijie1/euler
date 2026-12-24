"""Exact rational branch product and large-prime congruences."""
from fractions import Fraction as F
from math import factorial as fac, comb
from sympy import primerange

def values(N,r):
    f=[F(0)]+[F((-1)**(j-1), j*fac(j)) for j in range(1,2*N+1)]
    g=[-r]+[2*f[j]-(f[j//2] if j%2==0 else 0) for j in range(1,2*N+1)]
    D=[sum((-1)**j*g[j]*g[2*n-j] for j in range(2*n+1)) for n in range(N+1)]
    E=[D[j]*F(fac(j),2**j) for j in range(N+1)]
    return [sum(comb(n,j)*E[j] for j in range(n+1)) for n in range(N+1)]

def residue(v,p):
    return v.numerator*pow(v.denominator,-1,p)%p

if __name__=='__main__':
    N=180
    count=0
    for r in (F(0),F(1,2),F(7,13)):
        a=values(N,r)
        for p in primerange(3,N+1):
            if r.denominator%p==0:
                continue
            for n in range(p,min(N+1,(3*p+1)//2)):
                assert residue(p**3*a[n],p)==2,(r,n,p)
                count+=1
    print(count,'congruences verified')
