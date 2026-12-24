from math import gcd, lcm
from itertools import combinations, combinations_with_replacement
from verify_gamma_cmf_candidate_lattice import terms


def columns(ns):
    r = len(ns)
    first = [0]*r
    second = [0]*r
    for j in range(sorted(ns)[1]+1):
        t, deriv, fac = 1, 0, 1
        for h in range(j):
            fac *= h+1
            for a in ns:
                deriv = deriv*(a-h)-t
                t *= a-h
        H = sum(fac//k for k in range(1, j+1))
        y, rem = divmod(deriv*fac-(r-1)*H*t, fac**r)
        assert rem == 0
        x = t//fac**(r-1)
        for i in range(r):
            first[i] += x
            second[i] += y
            x, y = x*j, y*j+x
    return first, second


def test(ns):
    u, v = columns(ns)
    divisor = gcd(*(u[i]*v[j]-u[j]*v[i] for i, j in combinations(range(len(ns)), 2)))
    assert divisor == 1, (ns, u, v, divisor)
    return 1


if __name__ == "__main__":
    print(sum(test(ns) for r in (3, 4, 5, 6)
              for ns in combinations_with_replacement(range(11), r)))
    for n in [1, 2, 3, 7, 12, 32, 64, 100, 256]:
        for r in range(3, 9):
            for m in (n, 2*n):
                u, v, D = terms(n, m, r)
                s = (r-1)*sum(D//i for i in range(1, n+1))+sum(D//i for i in range(1, m+1))
                for a, b in [(0, 1), (7, 12), (5772156649, 10**10)]:
                    assert gcd(*(b*y-a*D*x for x, y in zip(u, v))) == gcd(b*D, b*s-a*D)
    print(9*6*2*3)
