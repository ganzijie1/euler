from fractions import Fraction as F
from sympy import primerange, n_order
from verify_gamma_dickmanrecipbinet import interpolant, value


def mod(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


def half_grid(limit):
    q, prod = [], [F(1)]
    for j in range(1, limit+1):
        x = F(2*j-1, 2)
        z = x**-2
        def ev(poly):
            return sum(c*z**i for i, c in enumerate(poly))
        c = (x-ev(q))/ev(prod)
        q = [a+c*b for a,b in zip(q+[0], prod)]
        prod = [a-x*x*b for a,b in zip(prod+[0],[0]+prod)]
        yield q


if __name__ == '__main__':
    bound = 101
    grid = list(half_grid(bound//2))
    total = extra = 0
    zeros = []
    for N in range(2, bound):
        poly = interpolant(N)
        s = value(poly, 0)
        for p in primerange(max(N+1,5), min(bound,2*N+1)+1):
            n = (p-1)//2
            d = int(n_order(4,p))
            if N == n:
                assert mod((4**n-1)*s,p) == 0
                continue
            r = N-n
            q = grid[r-1]
            expected = [-c for c in q]+[0]*(n-r)+q
            assert all(mod(p*p*c-e,p)==0 for c,e in zip(poly,expected))
            t = q[0]-sum(q[m]/(2*m*(2*m-1)) for m in range(d,r,d))
            assert mod(p*p*(4**n-1)*s-t,p)==0
            total += 1
            extra += int(r>d)
            if not mod(t,p):
                zeros.append((p,r,d))
    print(total, extra, zeros)
