"""Finite computations for the archimedean and local Fourier fibres."""
from flint import arb, ctx


def log_mod(a, p, k):
    # log(a^(p-1)) times p^(k-1) equals the first term modulo p^(2k-1).
    inc = pow(a, (p-1)*p**(k-1), p**(2*k-1)) - 1
    return inc//p**(k-1)*pow(p-1, -1, p**k) % p**k


def check(p, h):
    N = p**h
    groups = {j: [] for j in range(0, N, p)}
    sums = dict.fromkeys(groups, 0)
    lift = sums.copy()
    for i in range(1, N):
        if i % p:
            x = log_mod(i, p, h+1)
            groups[x % N].append(i)
            sums[x % N] += x//N
    for i in range(1, N*p):
        if i % p:
            x = log_mod(i, p, h+2)
            lift[x % N] += x//N
    offset = arb(N).log() + arb(p).log()/(p-1)
    d = []
    for j, group in groups.items():
        assert sorted(a % p for a in group) == list(range(1, p))
        assert (lift[j]-p*sums[j]) % (p*p) == 0
        d.append((offset+sum((arb(a)/N).digamma() for a in group)/(p-1))/N)
    err = sum(d) + arb.const_euler()/p
    assert err.contains(0) and abs(err) < arb(2)**-125
    return len(groups)


if __name__ == "__main__":
    ctx.prec = 192
    cases = [(5,1),(5,2),(5,3),(5,4),(7,2),(7,3),(11,2),(13,2),(17,2)]
    print(sum(check(p,h) for p,h in cases), "fibres in", len(cases), "cases")
