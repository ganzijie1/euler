from math import comb, factorial
from fractions import Fraction as F


def vectors(l, j):
    if l == 1:
        yield (j,)
    else:
        for i in range(j+1):
            for v in vectors(l-1, j-i):
                yield (i,)+v


def compare(l, j, ideal):
    def family(t):
        return [v for v in vectors(l, t) if not ideal or v[0]+v[1]]
    lower, upper = family(j), family(j+1)
    edges = []
    for a in lower:
        edges.append(sum(1 << i for i, b in enumerate(upper)
                         if all(x <= y for x, y in zip(a, b))))
    total = 0
    for mask in range(1, (1 << len(lower))-1):
        shadow = 0
        for i, edge in enumerate(edges):
            if mask >> i & 1:
                shadow |= edge
        assert shadow.bit_count()*len(lower) > mask.bit_count()*len(upper)
        total += 1
    return total


def series(l, n, m):
    H = [F(0)]
    for j in range(1, m+1):
        H.append(H[-1]+F(1, j))
    previous = None
    for j in range(n+2):
        w = factorial(j)*comb(n, j)**l*comb(m, j)
        p = w*(l*H[n-j]+H[m-j]-l*H[j]) if w else 0
        if previous is not None:
            u, v = previous
            a, b = n-j+1, m-j+1
            assert j**l*w == a**l*b*u
            assert j**l*p+l*j**(l-1)*w == a**l*b*v-(l*a**(l-1)*b+a**l)*u
        previous = w, p


print("strict comparisons", sum(compare(l, j, ideal)
      for l in range(2, 10) for j in range(1, 10)
      if comb(l+j-1, j) <= 15 for ideal in (False, True)))
for l in range(2, 11):
    for n in range(2, 21):
        for m in (n, n+1, 2*n):
            series(l, n, m)
print("recurrences", 9*19*3)
