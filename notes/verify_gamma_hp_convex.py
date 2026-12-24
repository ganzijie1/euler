"""Compare the nested congruences with Cramer's rule on both coordinates."""
from math import gcd, factorial
from random import Random

def check(L):
    rng = Random(277)
    r = [(1,0),(2,1)]
    for n in range(1,L):
        r.append(tuple(2*(n+1)*x-n*n*y for x,y in zip(r[n],r[n-1])))
    def slope(n):
        q,s = r[n]
        Q,S = [n*n*x for x in r[n-1]]
        m = factorial(n)**2
        assert s*Q-S*q == m
        h,k = 1,0
        a,b = q,Q
        while b:
            h,k = k,h-(a//b)*k
            a,b = b,a%b
        assert a==1
        u = (h*s+(1-h*q)//Q*S)%m
        assert (u*q-s)%m == (u*Q-S)%m == 0
        return u
    U = slope(L)
    total = 0
    for n in range(1,L+1):
        m = factorial(n)**2
        assert U%m == slope(n)
        q,s = r[n]
        Q,S = [n*n*x for x in r[n-1]]
        for i in range(12):
            b = rng.randint(1,m)
            a = b*U+rng.randint(0,10)*factorial(rng.randrange(L+1))**2
            h = gcd(a,b)
            a,b = a//h,b//h
            t = m//gcd(m,a-b*U)
            x,y = a*Q-b*S,b*s-a*q
            assert t==m//gcd(m,x,y)
            assert gcd(t*x//m,t*y//m)==1
            assert q*x+Q*y==b*m and s*x+S*y==a*m
            total += 1
    print(L,'levels and',total,'rational directions verified')

if __name__=='__main__':
    check(180)
