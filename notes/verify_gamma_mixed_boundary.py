"""Check the minimal positive endpoint directly from P=Q'-Q."""
from math import factorial, lcm, gcd, prod
from flint import fmpz_mat


def minimum(u,v,s,n):
    denom = lcm(*range(1,n+s+1))
    cols = []
    for k in range(u,n+1):
        col = [k*(denom//(k+i))-denom//(k+i+1) for i in range(s)]
        col += [prod(k-j for j in range(i)) for i in range(v+1)]
        cols.append(col)
    basis = fmpz_mat(fmpz_mat(cols).hnf().tolist()[:s+v+1]).transpose()
    sol = basis.solve(fmpz_mat([[int(i>=s)] for i in range(s+v+1)]))
    return lcm(*(int(x.denom()) for x in sol.entries()))


if __name__ == '__main__':
    count = 0
    for u in range(1,15):
        for v in range(1,7):
            for s in range(10):
                n = u+s+2*v
                G = gcd(u,s+v)
                g = G//gcd(G,lcm(*range(1,v+1)))
                assert minimum(u,v,s,n-1) == factorial(v)*g, (u,v,s)
                assert minimum(u,v,s,n) == factorial(v), (u,v,s)
                count += 2
    print('Verified', count, 'endpoints.')
