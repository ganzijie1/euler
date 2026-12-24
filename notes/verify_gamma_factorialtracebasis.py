from math import factorial
from flint import fmpz_mat


def basis(m, n):
    rows = []
    for r in range(m+1):
        c = [1]
        for i in range(n):
            nxt = [0]*(len(c)+1)
            for l, v in enumerate(c):
                nxt[l] -= (r+m*i+l+1)*v
                nxt[l+1] += v
            c = nxt
        a = [0]*m
        b = 0
        for l, v in enumerate(c):
            j = (r+l) % m
            a[j] += v
            b -= v*sum(factorial(k) for k in range(j,l+(r==m),m))
        rows.append([b]+a)
    return rows


def check(m, n):
    rows = basis(m, n)
    modulus = m**n*factorial(n)*factorial(m*n)
    s = [0]*m
    k, f = 0, 1
    while f:
        s[k % m] += f
        k += 1
        f = f*k % modulus
    for b, *a in rows:
        assert (b+sum(x*y for x, y in zip(a, s))) % modulus == 0
    assert abs(fmpz_mat(rows).det()) == modulus


if __name__ == '__main__':
    for m in range(1, 10):
        for n in range(1, 41):
            check(m, n)
    print('360 bases verified')
    for n in range(1, 80):
        u = fmpz_mat([[-2*n-1, 1, 0], [0, -2*n-2, 1], [-2*n-1, 1, -2*n-2]])
        assert u*fmpz_mat(basis(2, n)) == fmpz_mat(basis(2, n+1))
    print('79 transitions verified')
