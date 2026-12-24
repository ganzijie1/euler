from math import factorial
from random import Random
from flint import nmod_mat

prime = 1000003


def mul(x, a, b):
    return [(a*y+(b*x[i-1] if i else 0)) % prime for i, y in enumerate(x)]


def div(x, a, b):
    inv = pow(a, -1, prime)
    y = []
    for u in x:
        y.append((u-(b*y[-1] if y else 0))*inv % prime)
    return y


def verify(N, delta):
    g, l = -delta[0], len(delta)
    def seq(j):
        w = [1]+[0]*(l-1)
        for h, sign in [(a-j, -1) for a in N]+[(a+j, 1) for a in delta]:
            for k in range(1, h+1):
                w = div(w, k, sign)
            for k in range(-h):
                w = mul(w, -k, sign)
        return w

    entries = {j: seq(j) for j in range(-delta[-1]-1, N[-1]+2)}
    assert entries[g][0]
    for j in range(-delta[-1], N[-1]+2):
        v, w = entries[j], entries[j-1]
        for a in delta:
            v = mul(v, a+j, 1)
        for a in N:
            w = mul(w, a-j+1, -1)
        assert v == w
    for j, w in entries.items():
        for i, y in enumerate(w):
            if j < -delta[i] or j > N[i]:
                assert not y
    for endpoints in ([-a for a in delta], N[:l]):
        rows = []
        for i, j in enumerate(endpoints):
            v = entries[j]
            row = []
            for h in range(l):
                row.append(v[i])
                v = mul(v, j, 1)
            rows.append(row)
        assert nmod_mat(rows, prime).rank() == l
    assert entries[0][int(g > 0)]
    return 1


rng = Random(6321)
total = 0
for r in range(3, 9):
    for n in [3, 5, 7, 11]:
        for g in [0, 1, n-1]:
            for _ in range(4):
                N = sorted([n, n]+[rng.randint(n, 2*n) for _ in range(r-2)])
                delta = sorted([-g, 0]+[rng.randint(0, n) for _ in range(r-3)])
                total += verify(N, delta)
print(total)
