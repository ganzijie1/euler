from math import comb, factorial, gcd, lcm, prod
from fractions import Fraction
from collections import defaultdict
from sympy import primerange, factorint


def lift(c):
    m = len(c)-1
    # Conversion using unsigned Stirling numbers.
    s = [1]
    w = [0]*(m+2)
    for n in range(m+1):
        row = sum(c[j]*factorial(j)*s[j] for j in range(n+1))
        q,r = divmod(row,factorial(n))
        assert not r
        for j in range(n+1):
            w[j] += (-1)**j*comb(n,j)*q
        s = [0]+[s[j-1]+n*s[j] for j in range(1,n+1)]+[1]
    a = [0]+[(-1)**(j-1)*comb(m+1,j) for j in range(1,m+2)]
    for j in range(1,m+2):
        w[j] += w[0]*a[j]
    w[0] = 0
    u = defaultdict(int)
    for j in range(1,m+2):
        u[j] += w[j]+c[0]*a[j]
        for i in range(1,m+2):
            u[i*j] -= w[i]*a[j]
    logs = defaultdict(int)
    moments = [0]*(m+1)
    for x,v in u.items():
        for p,e in factorint(x).items():
            logs[p] += e*v
        for j in range(m+1):
            moments[j] += v
            v *= -x
    assert not any(logs.values())
    assert moments==[v*factorial(j) for j,v in enumerate(c)]


def check(m,d):
    g = prod(int(p)**((d-1)//(p-1)) for p in primerange(2,d+1))
    w = lcm(*range(m-d+1,m+1))
    b = lcm(m,w//gcd(g,w))
    c = [1]+[0]*m
    for p,e in factorint(b).items():
        if m%p**e==0:
            j,f = m,1
        else:
            j = max(range(m-d+1,m+1),key=lambda a:gcd(a,p**m))
            f = g
        assert j%p**e==0
        z = f//gcd(j,f)
        h = j//gcd(j,f)
        assert h%p**e==0
        c[j] -= f*(h//p**e)*pow(z,-1,p**e)
    t = -sum(Fraction(c[j],j) for j in range(1,m+1))
    assert t.denominator==b
    c[m] += m*int(t)
    lift(c)
    return b


if __name__=='__main__':
    values = [check(m,d) for m in range(1,41) for d in range(1,m+1)]
    print(len(values),max(values))
