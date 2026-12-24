from flint import fmpq, fmpz
from math import factorial


def slope(p, precision):
    b = fmpq(0)
    x = fmpz(factorial(p-1)+1)
    for j in range(1, 2*precision+4):
        b += 2*fmpq(x**j, j)
        b += 2*fmpq((-p)**j, j)*fmpq.bernoulli(j)*sum(
            fmpq(1, i**j) for i in range(1, p))
    a = -b/(p-1)
    modulus = p**precision
    return int(a.p)*pow(int(a.q), -1, modulus) % modulus


def check(p, limit):
    prec = 3*limit+12
    a = slope(p, prec)
    H, fac = [fmpq(0)], [fmpz(1)]
    for i in range(1, p*(limit+1)):
        H.append(H[-1]+fmpq(1, i))
        fac.append(i*fac[-1])
    hits = []
    for n in range(len(H)):
        d, r = divmod(n, p)
        stripped = sum((2*(p*H[n-p*j]-H[j])+(p-1)*a)/
                       (p**(2*j+1)*fac[j]**2*fac[n-p*j]**2)
                       for j in range(d+1))
        num, den = int(stripped.p), int(stripped.q)
        assert num
        v = 0
        while num % p == 0:
            v += 1
            num //= p
        while den % p == 0:
            v -= 1
            den //= p
        level = p*(p-1)*(v+1)+2*p*p*d-(2*d+1)*(p-1)**2
        assert level >= 0
        h = 2*d+1
        while h % p == 0:
            h //= p
        assert (level == 0) == (d > 0 and h == 1)
        if level == 0 and r == 0:
            assert ((-1)**(v % 2)*num+2*den) % p == 0
            hits.append(2*n)
    print(p, len(H), hits)


for pair in [(3, 45), (5, 65), (7, 30), (11, 15)]:
    check(*pair)
