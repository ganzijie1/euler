from fractions import Fraction as Q
from math import lcm
from collections import Counter
from sympy import factorint


def check(n, a, b):
    harmonic = Q()
    h = {}
    for i in range(1, n**3 + 1):
        harmonic += Q(1, i)
        if i in (n, n*n, n**3):
            h[i] = harmonic - Q(1, 2*i)
    k = round((b - a*(2*h[n]-h[n*n]))/(h[n]-2*h[n*n]+h[n**3]))
    w = Counter({n: 2*a+k, n*n: -a-2*k, n**3: k})
    d = b - sum(w[i]*h[i] for i in h)
    p = 1
    steps = []
    for level in range((n**3-1).bit_length()+1):
        for j in range(n << level, (n+1) << level):
            den = 4*j*(j+1)*(2*j+1)
            new = lcm(p, den)
            r = new//p
            assert j == n or r <= 2*(2*j+1)
            if r > 1:
                steps.append((j, den, r, new//den))
            p = new
    t = d*p
    assert t.denominator == 1
    t = int(t)
    for j, den, r, f in reversed(steps):
        u = t if j == n else (t*pow(f, -1, r)+r//2)%r-r//2
        assert (t-u*f)%r == 0
        t = (t-u*f)//r
        w[2*j] += u
        w[j] -= u
        w[2*j+2] -= u
        w[j+1] += u
    assert t == 0 and sum(w.values()) == a
    logs = Counter()
    total = harmonic = Q()
    assert min(w) >= n and max(w) <= 6*n**4
    for i in range(1, max(w)+1):
        harmonic += Q(1, i)
        if w[i]:
            for prime, power in factorint(i).items():
                logs[prime] += power*w[i]
            total += w[i]*(harmonic-Q(1, 2*i))
    assert not any(logs.values()) and total == b
    return sum(abs(c)/i**2 for i, c in w.items())


if __name__ == '__main__':
    for n in range(2, 10):
        print(n, [round(check(n, a, b), 6) for a, b in
                  [(0, 1), (7, 4), (-26, -15), (3, Q(2, 7))]])
