from math import factorial, comb, lcm
from fractions import Fraction as F
from sympy import Matrix, Symbol, expand, Poly

z = Symbol('z')


def check(N):
    d, K = 2*N + 1, 4*N
    D = factorial(d) * lcm(*range(1, d + 1))
    H = [F(0)]
    for i in range(1, K+5):
        H.append(H[-1] + F(1, i))
    rows = []
    for b in range(4):
        q = [comb(d, j)*j**b*comb(K-1-j, d-3) for j in range(d+1)]
        def Q(n):
            return sum(q[j]*comb(n,j) for j in range(d+1))
        diff = [Q(n)*H[n] for n in range(d+1)]
        p = []
        while diff:
            p.append(diff[0])
            diff = [v-u for u, v in zip(diff, diff[1:])]
        def pol(coeff):
            return Poly(sum(D*a*prod[j]/factorial(j) for j,a in enumerate(coeff)), z, domain='ZZ')
        prod = [z**0]
        for i in range(d):
            prod.append(prod[-1]*(z-i))
        def split(f):
            out = []
            for i in range(d+1):
                u = int(f.eval(i//2))
                out.append(u)
                f = (f-u).exquo(Poly(z-i//2,z))
            assert f.is_zero
            return out
        c = split(pol(q))
        f = -pol(p)
        for j in range(1,N+1):
            f += Poly((c[2*j]+(z-j)*c[2*j+1])*prod[j]*prod[j].diff(z),z)
        a = split(f)
        rows.append([sum(v[2*j+i]*z**j for j in range(N+1)) for v in (a,c) for i in (0,1)])
        for n in range(K+5):
            value = sum((a[2*j]+(n-j)*a[2*j+1]+H[n-j]*(c[2*j]+(n-j)*c[2*j+1]))*F(factorial(n)**2,factorial(n-j)**2) for j in range(min(n,N)+1))
            assert value == D*(H[n]*Q(n)-sum(p[j]*comb(n,j) for j in range(d+1)))
            if n<K:
                assert value == 0
    det = expand(Matrix(rows).det(method='berkowitz'))
    assert det != 0 and det == det.coeff(z,K)*z**K
    return len(str(abs(int(det.coeff(z,K)))))

if __name__ == '__main__':
    for N in range(1,10):
        print(N,check(N))
