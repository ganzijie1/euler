from math import lcm, comb
from sympy import primerange, isprime


def val(n, p):
    if not n:
        return 10**9
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def test(h, p):
    d = lcm(*range(1, h+1))
    harmonic = [0]
    for k in range(1, h+1):
        harmonic.append(harmonic[-1]+d//k)
    # V multiplied by d/h, a p-adic unit.
    v = [0]
    for j in range(h):
        v.append(v[-1]+comb(h, j)**2*(harmonic[h-j]-harmonic[j]))
    assert v[1:] == v[:0:-1] and v[1] % p
    e = 5 if p == 2 else 3
    j = h//(4 if p == 2 else p)
    assert min(val(x-v[1], p) for x in v[1:]) == val(v[j]-v[j+1], p) == e

    def row(s, q):
        return sum(v[k]*val(s+k, q) for k in range(1, h+1))

    a = [row(s, p) for s in range(h)]
    assert a[0] % p
    assert all((x-a[0]-v[s+1]+v[1]) % p**(e+1) == 0 for s, x in enumerate(a))
    assert min(val(x-a[0], p) for x in a) == val(a[j]-a[j-1], p) == e
    if h == 4:
        for q in (2, 7):
            assert sum(b*row(s, q) for b, s in zip(
                [-1591, 946, 646, 739, -739], [0, 1, 2, 3, 6])) == 0
    if p == 2 and isprime(2*h-1):
        shifts = [h-1, 2*h-1-j, 2*h-2-j]
        x, y = [[row(s, q) for s in shifts] for q in (2*h-1, 2)]
        b = [x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3)]
        for r in (x, y):
            assert sum(c*t for c, t in zip(b, r)) == 0
        assert val(sum(b), 2) == 5
        print("joint", h)


if __name__ == "__main__":
    count = 0
    for p in primerange(2, 150):
        h = 4 if p == 2 else p
        while h <= 1024:
            test(h, p)
            count += 1
            h *= p
    print("checked", count)
