"""Finite tests of block normalization and its first nonzero coefficients."""
from sympy import primerange
from math import comb


def check(p):
    modulus = p**4
    inv = [pow(h, -1, modulus) for h in range(1,p)]
    k = p*p*sum(a*a for a in inv)*pow(6,-1,modulus) % modulus
    assert k % p**3 == 0
    block = 1
    for n in range(1, 21):
        for a in inv:
            block = block*(1+(n-1)*p*a) % modulus
        assert (block-1+k*(n**3-n)) % modulus == 0
        c = comb(2*p*n,p*n)
        base = comb(2*n,n)
        assert c % modulus == base*(1-6*k*n**3) % modulus
    return k//p**3


if __name__ == '__main__':
    primes = list(primerange(7,200))
    residues = {p:check(p) for p in primes}
    print('Checked twice', len(primes)*20, 'congruences')
    print(list(residues.items())[:8])
