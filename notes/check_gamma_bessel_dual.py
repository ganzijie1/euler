"""Exact dual certificates for simultaneous rounding with congruences."""
from math import lcm,gcd
from flint import fmpz_mat as Mat
from check_gamma_bessel_period import pair


def certificate(n):
    d = [pair(i)[0] for i in range(n+1)]
    scale = lcm(*range(1,2*n+1))
    rows = []
    for i in range(1,n+1):
        best = [0]*(n+1)
        best[i] = scale
        best[0] = -scale*d[i]
        for j in range(i):
            m = lcm(i-j,i+j+1)
            assert (d[i]-d[j]) % m == 0
            row = [0]*(n+1)
            row[i] = scale//m
            row[j] = -scale//m
            row[0] -= scale*((d[i]-d[j])//m)
            x,y = best[i],row[i]
            g = gcd(x,y)
            a = pow(x//g,-1,y//g)
            b = (g-a*x)//y
            best = [a*c+b*e for c,e in zip(best,row)]
        assert best[i]*lcm(*range(1,2*i+1)) == scale
        rows.append(best)
    basis = Mat(rows)
    reduced, change = basis.lll(transform=True)
    assert reduced == change*basis
    assert reduced.rank() == n
    assert reduced*Mat([[x] for x in d]) == Mat(n,1)
    lengths = [sum(map(abs,row)) for row in reduced.tolist()]
    small = Mat([row for row,h in zip(reduced.tolist(),lengths) if h < 2*scale])
    assert small.rank() == n-3
    assert Mat([row[4:] for row in small.tolist()]).rank() == n-3
    assert max(lengths) < 28*scale
    relation = [10962,-281428,780340,-509887,13]+[0]*(n-4)
    assert Mat(small.tolist()+[relation]).rank() == n-3
    return int(max(lengths)), scale, small.rank()


if __name__ == '__main__':
    for n in [20]:
        size,scale,count = certificate(n)
        print(n, int(size)/scale,count,flush=True)
