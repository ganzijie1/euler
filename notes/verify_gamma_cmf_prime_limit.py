from math import comb, factorial
from verify_gamma_cmf_candidate_lattice import terms


def check(r, p, h, u):
    n = p**h*u
    s = (r-1)*(h-1)
    U, V, D = terms(n, n, r)
    a = (V[0]-r*sum(D//j for j in range(1, n+1))*U[0])//D
    d, rem = divmod(a, p**s)
    assert not rem
    assert (d-r*u**(r-1)-(h == 1)*(r-1)*u**r) % p == 0
    assert (U[0]-1+p**(s+h)*u**r) % p**(s+h+1) == 0


if __name__ == "__main__":
    cases = [(r, p, h, u) for r in range(3, 10)
             for p in (5, 7, 11, 13, 17) if p > r
             for h in (1, 2, 3) for u in range(1, p)
             if p**h*u <= 520]
    for case in cases:
        check(*case)
    print(len(cases))
