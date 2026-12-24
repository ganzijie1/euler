"""Exact checks of the universal odd Gamma coefficient identities."""
from math import comb, factorial
from random import Random

rng = Random(20261218)
count = 0
for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
    n = 2*p-1
    # Rows of signed Stirling numbers of the first kind.
    rows = [[1]]
    for i in range(n):
        row = rows[-1]
        rows.append([(a-i*b) % p for a,b in zip([0]+row, row+[0])])
    for rep in range(60):
        g = rng.randrange(p)
        z = [rng.randrange(p) for _ in range(n+1)]
        c = [0, -g]+[-factorial(k-1)*z[k] if k%2 else 0 for k in range(2,n+1)]
        B = [1]
        for i in range(n):
            B.append(sum(comb(i,j)*c[j+1]*B[i-j] for j in range(i+1)) % p)
        # n! q_n, without ever dividing by p.
        Q = [sum(x*y for x,y in zip(row,B)) % p for row in rows]
        assert Q[p] == z[p]
        for N in range(p,n+1):
            assert (not any(Q[p:N+1])) == (z[p]==0 and not any(z[3:N-p+2:2]))
        count += 1
print(count, 'odd Gamma jets verified')
