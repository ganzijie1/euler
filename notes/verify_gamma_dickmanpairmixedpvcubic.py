from flint import fmpz_poly as P
from fractions import Fraction as Q
from math import factorial as f
from random import Random

def reduce_poly(n,w):
    x=P([0,1])
    q,r=divmod(w,1-x*x)
    a=b=0
    for j in range(q.degree(),-1,-1):
        b=(n+j+1)*b+a
        a=(n+j+1)*a+int(q[j])
    return r+(1-x*x)*(a+(x-n-1)*b)

def test(n,w):
    x=P([0,1])
    u=reduce_poly(n,w)
    assert u.degree()<=3 and u(1)==w(1) and u(-1)==w(-1)
    assert reduce_poly(n,u)==u
    q,r=divmod(w-u,1-x*x)
    assert not r
    t=Q()
    a=b=0
    for j in range(q.degree()+1):
        v=f(n+j)*int(q[j])
        a+=v
        b+=v*t
        t+=Q(1,n+j+1)
    assert a==b==0
if __name__=='__main__':
    rng=Random(1576)
    for n in (1,2,6,20,47,121):
        for deg in range(100):
            test(n,P([rng.randrange(-10**6,10**6) for _ in range(deg+1)]))
    print(600)
