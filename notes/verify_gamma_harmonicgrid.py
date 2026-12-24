from math import gcd, lcm
from fractions import Fraction as F
from sympy import primerange, factorint, isprime
from flint import fmpz_mat
from verify_gamma_betafin import diff


def grid(N):
    L=lcm(*range(1,N))
    q=L&-L
    return L//2 if q+1==N and isprime(N) else L


def direct(m,N):
    M=lcm(*range(1,N+1))
    powers=[1]+list(range(2,2*m+1,2))
    primes=list(primerange(2,N+1))
    rows=[]
    H=0
    for a in range(1,N+1):
        f=factorint(a)
        H+=M//a
        rows.append([f.get(p,0) for p in primes]+[(M//a)**j for j in powers]+[1,H])
    A=fmpz_mat(rows).hnf()
    tail=[row[-2:] for row in A.tolist() if not any(row[:-2]) and any(row[-2:])]
    return tail==[[1,0],[0,M//grid(N)]]


def witnesses(m,N):
    n=2*m+1
    L=grid(N)
    d=1
    s=0
    for p in primerange(2,N):
        q=p
        while q*p<N:
            q*=p
        if L%q:
            q//=p
        if p>2:
            g,u=2,(q+1)//2
        elif q+2<=N:
            g,u=2,q//2+1
        else:
            g=min(factorint(q+1))
            u=(q+1)//g
        assert u>n and g*u<=N
        t=diff(1,n-1,u-n,g)
        assert t.denominator%q==0
        d=lcm(d,t.denominator)
        s=gcd(s,t.numerator)
    for x in range(1,6*n+1):
        s=gcd(s,diff(1,n-1,x,2).numerator)
    assert d==L and s==1
    print('witnesses',m,N,'ok')


if __name__=='__main__':
    for m in range(1,5):
        failures=[N for N in range(15,101) if not direct(m,N)]
        print('HNF',m,'failures',failures,flush=True)
    for m,N in [(1,900),(1,1025),(2,2500),(3,4900),(1,65537)]:
        witnesses(m,N)
