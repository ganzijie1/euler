"""Exact checks of local beta correction, including divisibility and moments."""
from fractions import Fraction
from math import comb, lcm
from sympy import primerange

def test(N,h,p):
    m=2*h
    r=p*((N-10*h)//p)
    s=(r-m-1)//2
    assert N//8<=s and 2*(s+m+1)<=N
    Q=(m+2)*comb(2*s+2*m+1,m+2)
    assert Q%p==0
    u=[Q//p*(-1)**j*comb(m+1,j)*comb(2*(s+j)+m-1,m) for j in range(m+2)]
    assert sum(u)==0
    c={s+j:-v for j,v in enumerate(u)}
    c.update({2*(s+j):v for j,v in enumerate(u)})
    d=lcm(*range(1,m+1))
    assert all(d*v%comb(t+h-1,h)==0 for t,v in c.items())
    for i in range(h):
        assert sum(Fraction(v,t+i) for t,v in c.items())==0
    # Subtract the common harmonic difference at t=s.
    delta=Fraction()
    total=Fraction()
    for j,v in enumerate(u):
        t=s+j
        total+=v*delta
        delta+=Fraction(1,2*t+1)-Fraction(1,2*t)
    assert total==Fraction(1,p)

if __name__=="__main__":
    count=0
    for h in [1,2,3,5,8,13,21,34]:
        N=512*h
        primes=list(primerange(100*h,N//2))
        for p in primes[::max(1,len(primes)//15)]+primes[-2:]:
            test(N,h,p)
            count+=1
    print(count,"exact beta checks passed")
