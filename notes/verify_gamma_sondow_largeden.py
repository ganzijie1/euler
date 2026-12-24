from math import comb,lcm
from flint import fmpz_poly
from sympy import primerange


def check(n):
    d = lcm(*range(1,n+1))
    h = [0]
    for k in range(1,n+1):
        h.append(h[-1]+d//k)
    a = [comb(n,k)**2 for k in range(n+1)]
    w = [0]
    for i in range(n):
        w.append(w[-1]+2*a[i]*(h[n-i]-h[i]))
    t = fmpz_poly([0,1])
    D = fmpz_poly(w[1:])
    A = fmpz_poly(a)
    N = fmpz_poly((D*D(-t)).coeffs()[::2])
    g = (1-t*t)*D(t*t)*D(-t)
    v = (1-t)*N
    u = t*D*v
    assert t*t*D*g == u(t*t)
    count = [0,0]
    for q in primerange(4*n+1,10*n+30):
        r = int(w[1]%q==0)
        j = (q-4*n+1+2*r)//2
        b = t**(2*j+1)*g-t**j*v
        assert b(1)==0 and (A*b).degree()==q+1+2*r
        assert sum((A*b).coeffs()[q:])%q
        count[r] += 1
    return count


if __name__ == "__main__":
    print([sum(a) for a in zip(*(check(n) for n in range(1,81)))])
