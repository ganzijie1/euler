from math import gcd, log
from flint import fmpq
from verify_gamma_harmonic_density import count


def integral(t):
    if t < 0:
        return -integral(-t)
    value = min(t, 0.5)
    for d in range(1, int(t/2)+1):
        phi = sum(gcd(i, d) == 1 for i in range(1, d+1))
        value += phi/d*log(t/(2*d))
    return value


def exact(k, g):
    T = 4**k
    # Continuous measure, from disjoint rational intervals.
    lo = g-fmpq(1, k*T)
    hi = g+fmpq(1, k*T)
    result = fmpq(0)
    for b in range(1, T//2+1):
        a = int((2*g.p*b+g.q)//(2*g.q))
        if gcd(a, b) != 1:
            continue
        left = fmpq(2*a*T-1, 2*T*b)
        right = fmpq(2*a*T+1, 2*T*b)
        result += max(0, min(hi, right)-max(lo, left))
    return float(result/(hi-lo))


for k in (5, 7, 9):
    T = 4**k
    errors = []
    for q in (1, k, 2*k, 3*k):
        for t in (0, 0.5, 1, 2, 2.5, 4, 5):
            g = (1+fmpq(int(2*t), 2*T))/q
            r = q/k
            predicted = (integral(t+r)-integral(t-r))/(2*r)
            measured = exact(k, g)
            sampled = count(k, g)/T
            errors.append((abs(measured-predicted), abs(sampled-measured)))
    print(k, *(max(column) for column in zip(*errors)), flush=True)
