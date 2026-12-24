from math import comb, gcd, lcm, log, factorial
from fractions import Fraction


def data(n, m):
    D = lcm(*range(1, m+1))
    H = [0]
    for j in range(1, m+1):
        H.append(H[-1]+D//j)
    u, v = [], []
    for j in range(n+1):
        t = factorial(j)*comb(n, j)**2*comb(m, j)
        c = 2*H[n-j]+H[m-j]-2*H[j]
        U = (t, j*t, j*j*t)
        V = (t*c, j*t*c+D*t, j*j*t*c+2*D*j*t)
        u.append(U)
        v.append(V)

    def last(row):
        a, b, c = row
        return n*n*m*a-(n*n+2*n*m)*b+(2*n+m)*c

    for j in range(n+1):
        assert u[j][2] == (last(u[j-1])-(j-1)*u[j-1][2] if j else 0)
        assert v[j][2] == (last(v[j-1])-(j-1)*v[j-1][2]-D*u[j-1][2] if j else 0)
    assert last(u[n]) == n*u[n][2]
    assert last(v[n]) == n*v[n][2]+D*u[n][2]
    return D, list(map(sum, zip(*u))), list(map(sum, zip(*v)))


def height_test(d):
    def walk(i, last, value):
        if i == d+1:
            return [value]
        choices = range(max(1, last))
        return [x for r in choices for x in walk(i+1, r, value+(d-3*i)*r)]
    values = walk(0, d+2, 0)
    assert min(values) == 0 and values.count(0) == 2
    assert sum((d-3*i)*(d+1-i) for i in range(d)) == 2*d


for d in range(1, 16):
    height_test(d)

for n in [5, 12, 25, 50, 100, 200, 400, 800]:
    for m in (n, n+n//2, 2*n):
        D, u, v = data(n, m)
        rows = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (n*n, -2*n, 1)]
        results = []
        for row in rows:
            a = sum(i*j for i, j in zip(row, u))
            b = sum(i*j for i, j in zip(row, v))
            assert a
            denominator = Fraction(b, a*D).denominator
            results.append((log(denominator)/(n*log(n)), log(gcd(a, factorial(2*n)))/(n*log(n))))
        print(n, m, *(round(t, 5) for t in map(min, zip(*results))))
