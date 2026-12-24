"""Local residue of the doubled Bernoulli approximation before rounding."""
from flint import fmpq
from sympy import primerange
from math import lcm


def check(k):
    m=1<<k
    h=[fmpq(0)]
    for i in range(1,m+1):
        h.append(h[-1]+fmpq(1,i))
    g=k*h[m//2]-(k-1)*h[m]-fmpq(k+1,2*m)
    z=fmpq(0)
    for i in range(m-1,0,-1):
        z=(z+(k*4**i-k+1)*fmpq.bernoulli(2*i)/(2*i))/(m*m)
    w=2*lcm(*range(1,m+1))
    r=w*z-(w*z+fmpq(1,2)).floor()
    u=w*(g+z)-r
    assert u.q==1
    count=divides=0
    for p in primerange(m//2+1,m):
        t=(2*m-2)//(p-1)
        x=h[t]+1-k
        assert (p*(g+z)-x).numerator%p==0
        assert ((w//p)*x-r-u).numerator%p==0
        assert r.q%p
        count+=1
        divides+=int(u.p%p==0)
    print(m,count,divides)


if __name__=='__main__':
    for k in range(4,12):
        check(k)
