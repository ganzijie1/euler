from fractions import Fraction as Q
from math import factorial


def direct(m, n, r):
    f = [Q(0), Q(1)]
    for i in range(m-1):
        f.append(sum(r*f[j]/factorial(i-j) for j in range(i+1))/((i+1)*(i+2)))
    a = [Q(n**i, factorial(i)) for i in range(m)]
    for _ in range(m):
        for i in range(m):
            a[i] -= sum(a[i-j]*f[j+1] for j in range(1,i+1))
    return a[-1]


count = 0
for m in range(1,17):
    s = (m-1)//2
    c = Q(1)
    for j in range(m, 2, -2):
        c *= Q(2-j,j-1)
    for n in range(-4,9):
        row = [direct(m,n,r) for r in range(s+4)]
        expected = c if m%2 else c*(n+Q(m-2,4))
        assert row[0] == Q(n**(m-1),factorial(m-1))
        for _ in range(s):
            row = [b-a for a,b in zip(row,row[1:])]
        assert all(q == expected*factorial(s) for q in row), (m,n,row,expected)
        count += 1
print(count, "residue coefficient pairs verified")
