from math import ceil, gcd, log, pi
from verify_gamma_harmonic_packet import data


def count(k, center, test=False):
    T = 4**k
    n, d = map(int, (center.p, center.q))
    den = d*k*T*T
    base = n*k*T*T + (1-T)*d
    total = 0
    for b in range(1, T//2+1):
        a = (2*b*n+d)//(2*d)
        if gcd(a, b) != 1:
            continue
        # |b*(base+2*i*d)-a*den| <= den/(2T)
        offset = a*den-b*base
        margin = den//(2*T)
        lo = max(0, (offset-margin+2*b*d-1)//(2*b*d))
        hi = min(T-1, (offset+margin)//(2*b*d))
        total += max(0, hi-lo+1)
    if test:
        brute = sum(any(2*T*min((b*r) % den, (-b*r) % den) <= den
                        for b in range(1, T//2+1))
                    for r in range(base, base+2*d*T, 2*d))
        assert total == brute
    return total


if __name__ == "__main__":
    from flint import fmpq
    for k in range(3, 12):
        T = 4**k
        M = ceil(log(k*T)/(6*(1+log(pi/3))))
        g, _ = data(M)
        hits = count(k, g, k <= 5)
        control = count(k, fmpq(1, 2), k <= 5)
        assert control == (T if k >= 4 else 3*T//4)
        print(k, M, hits, round(hits/T, 7), flush=True)
