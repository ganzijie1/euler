"""Exact checks of the local derivative denominators and moment corrections."""
from math import comb, factorial, gcd, lcm, isqrt
from fractions import Fraction as Q

def verify(a,b,N):
    common=1
    for n in range(1,N+1):
        A,B=2**n-1,3**n-1
        g=gcd(A,B)
        f=b*(1-factorial(n))-a*n
        h=g//gcd(g,f)
        w=(-h*f//g*pow(B//g,-1,A//g))%(A//g)
        v=Q(w,h)
        u=(-f-B*v)/A
        assert -A*u-B*v==f
        assert lcm(u.denominator,v.denominator)==h
        common=lcm(common,h)
    for p in range(5,2*N+2):
        if any(p%i==0 for i in range(2,isqrt(p)+1)):
            continue
        if p<=N+1 and (2*b+a)%p:
            assert common%p==0
        if p>N+1 and p%24 in (1,23):
            if ((2*b+a)**4-(2*b)**4)%p:
                assert common%p==0
    print(a,b,N,common.bit_length())

def legendre(n):
    for length in (2,4):
        for j in range(n+1):
            # expansion on [0,1] after affine change x=1+length*y
            ans=sum(Q(length*comb(j,k)*length**k*comb(n,l)*comb(n+l,l)
                      *(-1)**(n-l),k+l+1) for k in range(j+1) for l in range(n+1))
            expected=Q(length**(n+1),(2*n+1)*comb(2*n,n)) if j==n else 0
            assert ans==expected

if __name__=="__main__":
    for n in range(24):
        legendre(n)
    for a,b in [(1,2),(4,7),(228,395),(-2,1),(0,1)]:
        verify(a,b,1024)

