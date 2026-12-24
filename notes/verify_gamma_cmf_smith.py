from itertools import combinations_with_replacement
from flint import fmpz_mat


def polynomial(ns):
    c = [1]
    for a in ns:
        c = [a*y-x for x, y in zip([0]+c, c+[0])]
    return c


def transfer(ns, ms):
    r = len(ns)
    curr = list(ns)
    unit = fmpz_mat([[int(i == j) for j in range(r)] for i in range(r)])
    P = unit
    factors = []
    for i in range(r):
        while curr[i] > ms[i]:
            h = curr[i]
            factors.append(h)
            c = polynomial(curr)
            c[-2] -= 1
            T = fmpz_mat([[int(j == k+1) for j in range(r)] for k in range(r-1)]
                         +[[-x*c[-1] for x in c[:-1]]])
            P = (h*unit-T)*P
            curr[i] -= 1
    c = polynomial(factors)+[0]*r
    Q = fmpz_mat([[int(i == j) if i*j == 0 else c[j-i] if j >= i else 0
                   for j in range(r)] for i in range(r)])
    return P, Q


if __name__ == "__main__":
    for r in range(3, 8):
        failures = []
        count = 0
        for ns in combinations_with_replacement(range(6), r):
            P, Q = transfer(ns, [0]*r)
            count += 1
            if P.snf() != Q.snf():
                failures.append(ns)
        print(r, count, len(failures), failures[:2])
