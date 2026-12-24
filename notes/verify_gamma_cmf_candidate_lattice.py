from math import gcd, isqrt, lcm, log, comb, factorial
from flint import fmpz_mat


def terms(n, m, r):
    D = lcm(*range(1, m+1))
    h = [0]
    for i in range(1, m+1):
        h.append(h[-1]+D//i)
    u, v = [0]*r, [0]*r
    w = 1
    for j in range(n+1):
        c = (r-1)*(h[n-j]-h[j])+h[m-j]
        x, y = w, w*c
        for i in range(r):
            u[i] += x
            v[i] += y
            x, y = x*j, y*j+D*x
        if j < n:
            w, rem = divmod(w*(n-j)**(r-1)*(m-j), (j+1)**(r-1))
            assert not rem
    return u, v, D


def lattice(n, m, r, a, b):
    u, v, D = terms(n, m, r)
    w = [b*y-a*D*x for x, y in zip(u, v)]
    g = gcd(*w)
    normal = fmpz_mat([[x//g] for x in w])
    H, L = normal.hnf(transform=True)
    assert H[0, 0] == 1 and L*normal == H
    B = fmpz_mat(L.tolist()[1:]).lll()
    assert (B*normal).is_zero()
    gram = B*B.transpose()
    assert gram.det() == sum((x//g)**2 for x in w)
    return tuple(round(t, 6) for t in
                 (log(int(gram[0, 0]))*(r-1)/(2*n*log(n)),
                  log(g)/(n*log(n)), log(abs(w[0]))-log(b*D*u[0])))


if __name__ == "__main__":
    for n in (8, 16, 32, 64, 128, 256):
        for r in (3, 4, 5):
            for m in (n, 2*n):
                results = [lattice(n, m, r, a, b) for a, b in
                           ((0, 1), (7, 12), (5772156649, 10**10))]
                if n == 256:
                    print(n, m, r, results, flush=True)
