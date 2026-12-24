from flint import fmpz_mat
from sympy import primerange, isprime
from math import lcm


def rank_test(n, end, integral=False, full=False):
    rows = []
    for p in primerange(2, end+1):
        powers = [p]
        while powers[-1]*p <= end:
            powers.append(powers[-1]*p)
        rows.append([sum(j % r == 0 for r in powers) for j in range(n, end+1)])
        if 2*p >= n:
            scale = 2*lcm(*range(1, end//p+1))
            cumulative = [0]
            for m in range(1, end//p+1):
                cumulative.append(cumulative[-1]+scale//m)
            rows.append([cumulative[j//p]-(scale//(2*(j//p)) if j%p == 0 else 0)
                         for j in range(n, end+1)])
    if integral:
        if full:
            den = 2*lcm(*range(1, end+1))
            total = 0
            harmonics = []
            for j in range(1, end+1):
                total += den//j
                if j >= n:
                    harmonics.append(total-den//(2*j))
            for row in rows:
                row.append(0)
            rows.append(harmonics+[-den])
            rows.append([1]*(end-n+1)+[0])
        else:
            rows.append([1]*(end-n+1))
        h = fmpz_mat(rows).transpose().hnf()
        return next((row[-1] for row in h.tolist()
                     if row[-1] and not any(row[:-1])), 0)
    r = fmpz_mat(rows).rank()
    rows.append([1]*(end-n+1))
    return fmpz_mat(rows).rank()-r


if __name__ == '__main__':
    for n in [50, 80, 120, 160, 200, 240, 300, 400]:
        p = max(p for p in primerange(3*n//4+1, n)
                if isprime(2*p-1) or isprime(2*p+1))
        assert rank_test(n, 3*p-1) == 0
        assert rank_test(n, 3*p) == 1
        print(n, 3*p, flush=True)
    for n in [40, 60, 80, 100, 120, 150, 200, 300]:
        print(n, [rank_test(n, n*i//2) for i in [4, 5, 6, 7, 8]], flush=True)
