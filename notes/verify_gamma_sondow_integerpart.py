from math import comb, gcd, lcm
from flint import fmpz_poly
from sympy import primerange


def data(n):
    d = lcm(*range(1,n+1))
    h = [0]
    for k in range(1,n+1):
        h.append(h[-1]+d//k)
    a = [comb(n,k)**2 for k in range(n+1)]
    w = [0]
    for i in range(n):
        w.append(w[-1]+a[i]*(h[n-i]-h[i]))
    c = gcd(*w)
    t = fmpz_poly([0,1])
    F = fmpz_poly([x//c for x in w[1:]])
    A = fmpz_poly(a)
    N = fmpz_poly((F*F(-t)).coeffs()[::2])
    G = (1+t)*F(-t)*A*F(t*t)
    return t,A,F,N,G


def verify(n):
    t,A,F,N,G = data(n)
    stats = [0]*4
    for q in primerange(2,2*n*n+1 if n<=30 else 4*n+1):
        Q = q
        while Q*q<=2*n*n or Q<=4*n:
            Q *= q
        e = next(i for i in range(q%2,4*n,2) if G[i]%q)
        j = (Q-e-2)//2
        assert 0<=j and 2*j+4*n<2*Q and Q<=16*n*n
        L = 1
        while L*q<=n:
            L *= q
        stats[0 if q==2 else 1 if n//L!=q-1 else 2 if L==1 else 3] += 1
        if n<=16:
            b = t**(2*j+1)*(1-t*t)*F(t*t)*F(-t)-t**j*(1-t)*N
            assert b(1)==0
            assert (sum((A*b).coeffs()[Q:])+G[e])%q==0
    return stats


if __name__ == "__main__":
    print([sum(x) for x in zip(*(verify(n) for n in range(2,151)))])
