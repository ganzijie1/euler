"""Exact coefficient checks for both extractions on phase monomials."""
from math import factorial, comb
from check_gamma_ein_prime_jets import Q, Poly, ein


def mul(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u


def exp_jet(a, b, length):
    re, im = [Q(0)]*length, [Q(0)]*length
    x, y = 1, 0
    for i in range((length+1)//2):
        re[2*i] = Q(x, factorial(i))
        im[2*i] = Q(y, factorial(i))
        x, y = mul((x,y), (a,b))
    return Poly(re), Poly(im)


def compare(x, y, p):
    for a,b in zip(x,y):
        d = a-b
        assert d.q % p and d.p % p == 0, (p,d)


def test(p, a, b, degree):
    size = p*(2*p+4)
    u = 2*ein(1,size)-ein(2,size)-Q(4,9)
    trunc = u.truncate(p)
    exp = exp_jet(a,b,size)
    seq = [exp]
    for j in range(degree):
        seq.append(tuple((g*u).truncate(size) for g in seq[-1]))
    count = 0
    for l in range(degree+1):
        for j in range(p):
            left = tuple(p**(2*l)*g[p*l+j] for g in seq[-1])
            right = tuple((-2)**l*comb(degree,l)*g[j] for g in seq[degree-l])
            compare(left,right,p)
            count += 1
    reduced = tuple((g*trunc**degree).truncate(size) for g in exp)
    factor = (1,0)
    for n in range(p):
        for j in range(p):
            left = tuple((-p)**n*factorial(n)*g[2*p*n+j] for g in reduced)
            right = mul(factor,tuple(g[j] for g in seq[-1]))
            compare(left,right,p)
            count += 1
        factor = mul(factor,(a,-b))
    return count


if __name__ == "__main__":
    print(sum(test(p,a,b,p+1) for p in (7,11,19) for a,b in
              [(-2,3),(-1,0),(0,1),(-7,11)]), "Gaussian checks passed")
