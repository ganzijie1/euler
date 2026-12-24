from flint import fmpq, fmpz


def root(p, d, r):
    n = p*d+r
    harmonic = [fmpq(0)]
    for i in range(1, n+1):
        harmonic.append(harmonic[-1]+fmpq(1, i))
    v, total, weight = fmpq(0), 0, fmpz(1)
    for j in range(d+1):
        v += weight*(p*harmonic[n-p*j]-harmonic[j])
        total += weight
        for k in range(p):
            weight *= (n-p*j-k)**2
        weight //= (p*(j+1))**2
    return -2*v/((p-1)*total)


for p, levels in [(5, 4), (7, 3), (11, 2), (13, 2)]:
    for s in range(1, levels+1):
        d = (p**s-1)//2
        exp = (p-1)*p**(s-1)-s
        ref = root(p, (p**(s+1)-1)//2, 0)
        for r in range(p):
            diff = root(p, d, r)-ref
            assert diff.q % p != 0
            assert (diff.p-2*p**exp*diff.q) % p**(exp+1) == 0
        print(p, s, exp, 'OK', flush=True)
