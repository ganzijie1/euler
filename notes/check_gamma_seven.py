"""Exact rational verification of the seven-factor correction tree."""
from math import gcd, lcm, prod
from fractions import Fraction as F

def d(m):
    return prod((2*m+1,3*m+1,3*m+2,4*m+1,4*m+3,6*m+1,6*m+5))

def verify(R,Y):
    a = {1:1,2:-42,3:207,4:-256,6:90}
    assert all(sum(F(v,j**k) for j,v in a.items())==0 for k in (0,1,2,4))
    r = F(123456789,lcm(*range(1,Y+1)))
    D = 1
    nodes = []
    for i in range((2*Y-1).bit_length()+1):
        for n in range(R<<i,(R+1)<<i):
            h = sum(F(x,n*j+t) for j,x in a.items() for t in range(j))
            assert h*d(n)==140
            q = d(n)//gcd(D,d(n))
            if n!=R:
                m,e = divmod(n,2)
                root = (4*m+1+2*e)*(3*m+1+e)*(6*m+1+4*e)
                assert gcd(d(n),d(m))%root==0
                assert q*root<=d(n)
            D *= q
            if q>1:
                nodes.append((n,q,h))
    assert D%lcm(*range(1,Y+1))==0
    z = int(r*D)
    total = cost = F(0)
    for n,q,h in reversed(nodes):
        u = D//d(n)
        b = z if n==R else (z*pow(u,-1,q)+q//2)%q-q//2
        total += b*h
        if n!=R:
            cost += abs(b*h)/140
        assert (z-b*u)%q==0
        z = (z-b*u)//q
        D //= q
    assert total==140*r and z==0 and D==1
    assert cost*R**3 <= F(1,54)
    return float(cost*R**3)

if __name__=='__main__':
    print([verify(R,Y) for R in (5,11,43,107) for Y in (32,64,127)])
