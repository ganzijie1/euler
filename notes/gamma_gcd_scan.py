"""Scan complete scale-two gcds, including factors larger than the index."""
from flint import fmpz
from sympy import factorint


def scan(limit):
    v, u, s, t, i, j = map(fmpz, (1, 3, 1, -1, 0, 4))
    first = {}
    for n in range(2, limit+1):
        k = (n-1)**2
        un = (2*n+1)*u-k*v
        tn = (2*n-3)*t-k*s
        delta, rem = divmod(un-(-1)**n*tn, n)
        assert not rem
        jn = (2*n+1)*j-k*i+2*delta-2*(n-1)*v
        v, u, s, t, i, j = u, un, t, tn, j, jn
        binary = n-n.bit_count()+2-n.bit_length()
        odd = u.gcd(j) >> binary
        assert odd % 2
        if odd > 1:
            for p, exponent in factorint(int(odd)).items():
                key = (p, n % p)
                if key not in first:
                    assert n < p
                    print("Prime, residue:", p, n, flush=True)
                first[key] = max(exponent, first.get(key, 0))
    return first


if __name__ == "__main__":
    print(scan(6000))
