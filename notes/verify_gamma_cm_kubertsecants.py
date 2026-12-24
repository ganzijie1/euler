"""Exact comparison of normalized weights on finite rational grids."""
from collections import defaultdict
from math import gcd


def check(n):
    units = [u for u in range(1, n) if gcd(u, n) == 1]
    rows = [[u*i % n for u in units] for i in range(n)]
    groups = defaultdict(set)
    for i in range(2, n):
        for j in range(1, min(i, n-i+1)):
            row = [a-b for a, b in zip(rows[i], rows[j])]
            g = gcd(*row)
            groups[tuple(a//g for a in row)].add(n//gcd(n,i,j))
    quotients = {a//gcd(a,b) for group in groups.values()
                 for a in group for b in group}
    assert all(120 % d == 0 for d in quotients)
    if n == 360:
        assert {8, 3, 5} <= quotients
    print(n, len(groups), sorted(quotients))


if __name__ == '__main__':
    for n in [60, 120, 180, 210, 240, 360, 420]:
        check(n)
