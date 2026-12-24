from fractions import Fraction as F
from math import prod, comb, factorial, gcd
from sympy import Matrix, nextprime


def check(p, m):
    b = int(nextprime(max(p, m)))
    A, d = 8, 2
    roots = {F(r,b*h) for h in range(1,m+1) for r in range(1,b*p*h)}
    D = 2*d+len(roots)+1
    H = [F(0)]
    for i in range(1, max(m*b*(A+D+p), 2*m*m)+1):
        H.append(H[-1]+F(1,i))
    def h(i):
        return H[i]-F(1,2*i)
    def f(j,n):
        return h(p*j*n)-h(j*n)/p
    r = m//p
    G = Matrix([[f(j,2*n)-f(j,n) for n in range(1,2*m+1)]
                for j in range(1,r+1)])
    assert G.rank() == r
    for j in range(1,m+1):
        if j % p == 0:
            continue
        x = F(1,b*j)
        def R(t):
            return (t*(t+p))**d*prod(t*y.denominator+y.numerator for y in roots if y!=x)
        z = R(-x)*(-b*j)**D*factorial(D)/prod(b*j*(A+l)+1 for l in range(D+1))
        coeffs = [(-1)**(D-l)*comb(D,l)*R(A+l) for l in range(D+1)]
        for k in range(1,m+1):
            def V(i):
                return h(k*b*(i+p))-h(k*(i+p))-h(k*b*i)+h(k*i)
            assert sum(c*V(A+l) for l,c in enumerate(coeffs)) == (z*j/k if k%j==0 else 0)
    for s in (4, 8, 16):
        low, xs, stride = 4*s*s, [], 1
        while len(xs) <= s:
            n = (low+stride-1)//stride
            for i in range(n, n+p*stride):
                if i % p and len(xs) <= s:
                    xs.append(stride*i)
            stride *= p
        for x in xs:
            L = prod(F(x,y-x) for y in xs if y != x)
            assert gcd(L.denominator,p) == 1


if __name__ == "__main__":
    for p,m in [(2,4),(3,4),(5,3),(2,6)]:
        check(p,m)
        print(p,m,"passed")
