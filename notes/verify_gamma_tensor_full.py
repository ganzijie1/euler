"""Exact modular tests of the local triangular inversion in gamma_inverse_tensor_full_zh."""
from math import comb, prod
from itertools import product


def val(n, p):
    t = 0
    while n % p == 0:
        n //= p
        t += 1
    return t


def test(p, K, s, r, m, q, d=6):
    P = p**K
    b = sum(val(j-i, p) for j in range(2*s+2) for i in range(j))
    assert K > b and p**b < 10000
    mod = p**(b+1)
    M = m*q**(r-1)
    k = d+s+1
    y = (P+M-1)//M
    assert M % p and y-k >= d and y > (4*s+6)*M
    # Only multiples of step survive in P*H_n modulo mod.
    step = p**(K-b)
    harm = [0]
    for j in range(1, 2*P//step+1):
        v = val(j, p)
        harm.append((harm[-1]+p**(b-v)*pow(j//p**v, -1, mod)) % mod)
    lam = {}
    for a in product(range(s+2), repeat=r):
        j = prod(n-i for n, i in zip([m]+[q]*(r-1), a))
        lam[j] = lam.get(j, 0)+(-1)**sum(a)*prod(comb(s+1, i) for i in a)
    rows = []
    for t in range(2*s+2):
        x = y+t
        row = [0]*(s+1)
        for u in range(k+1):
            i = x-u
            for j, c in lam.items():
                n = i*j
                assert n < 2*P
                for h in range(s+1):
                    row[h] += (-1)**u*comb(k,u)*i**d*c*n**h*harm[n//step]
        for v, prev in enumerate(rows):
            for h in range(s+1):
                row[h] -= (-1)**(t-v)*comb(k,t-v)*prev[h]
        row = [z % mod for z in row]
        want = [x**d*(M*x)**h % mod for h in range(s+1)]
        assert row == want, (p,s,r,t,row,want)
        rows.append(row)
    return len(rows)*(s+1)


if __name__ == '__main__':
    cases = [(2,55,2,3,10001,5),(3,34,2,3,10000,4),(5,22,2,3,10001,4),
             (2,31,1,2,501,3),(7,12,2,2,201,4),(101,5,1,4,150,3),
             (1000003,1,1,3,7,3),(1000003,1,2,2,8,4)]
    print(len(cases), 'cases,', sum(test(*args) for args in cases), 'entries verified')
