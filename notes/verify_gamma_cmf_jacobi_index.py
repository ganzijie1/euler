from math import comb, factorial
from flint import fmpz_mat
from sympy import primerange


def vp(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def costs(weights, p):
    if len(weights) == 1:
        return weights
    sub = []
    for a in range(min(p, len(weights))):
        sub.extend(c-i for i, c in enumerate(costs(weights[a::p], p)))
    return sorted(sub, reverse=True)


def verify(x, d, s):
    top = x+2*d+s
    c = [comb(x+d+j, d) for j in range(d+s+1)]
    A = fmpz_mat([[c[j]*comb(d, j-i)*(-1)**(d-j+i) if i <= j <= d+i else 0
                   for i in range(s+1)] for j in range(d+s+1)])
    B = A.snf()
    diag = [abs(int(B[i, i])) for i in range(s+1)]
    for p in primerange(2, top+1):
        w = [vp(i, p) for i in c]
        for a in range(1, max(w)+2):
            weights = [min(t, a) for t in w]
            growth = sum(costs(weights, p)[:d])+sum(vp(factorial(i), p) for i in range(d))
            result = sum(weights)-growth
            assert result == sum(min(a, vp(i, p)) for i in diag)
            if p*p > top:
                r = d % p
                assert result == sum((x+j) % p >= p-r for j in range(s+r-p+1))
    return 1


if __name__ == "__main__":
    print(sum(verify(x, d, s) for d in range(1, 13)
              for x in (d, d+2, 2*d+5) for s in range(13)))
