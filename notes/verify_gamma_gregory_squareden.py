from flint import fmpz_poly, fmpq
from sympy import primerange
from math import comb, log, factorial, lcm


def verify(n):
    N=4*n+2
    M=N//2
    a=n+1
    poly=fmpz_poly([1])
    for i in range(M):
        poly*=fmpz_poly([-a-i,1])
    g=poly**2
    J=sum(fmpq(g[i],i+1) for i in range(N+1))
    denom=int(J.q)
    D=factorial(N)*lcm(*range(1,N+2))
    assert D%denom==0
    checks=0
    exceptions=[]
    for p in primerange(3,N+2):
        if p*p<=N+1:
            continue
        ell,r=divmod(M,p)
        if 2*r<p-1-2*ell:
            assert denom%p
            checks+=1
        if p<2*r<2*p-2*ell-2:
            d=p-r-1
            h=2*ell+1
            w=sum(comb(d,j)**2*(pow(a+r+j,h,p)-pow(a+r+j-1,h,p))
                  for j in range(d+1))
            residue=-w*pow(h*factorial(d)**2,-1,p)%p
            value=J*p
            assert int(value.p)*pow(int(value.q),-1,p)%p==residue
            if not residue:
                exceptions.append(p)
            checks+=1
    print(N,checks,exceptions,round(log(denom)/N,6),
          round((log(int(J.p))-log(D))/N,6))


if __name__=='__main__':
    for n in (12,25,50,100,200,400,800):
        verify(n)
