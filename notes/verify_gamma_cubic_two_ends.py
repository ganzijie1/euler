from math import comb, factorial, gcd, lcm, log
from itertools import combinations
from flint import nmod_mat


def monomials(n, size):
    if size == 1:
        yield (n,)
    else:
        for i in range(n+1):
            for rest in monomials(n-i, size-1):
                yield (i,)+rest


def check(d, r, N, L):
    prime = 1000003
    m = N-1
    cols = [v for v in monomials(d-1, 5) if sum(v[3:]) < r]
    out = [v for v in monomials(d, 5) if sum(v[3:]) <= r]
    k = 2*len(cols)
    h = sum((j+1)*comb(d-j+2, 2) for j in range(1, r+1))
    g = h-r*comb(d-r+1, 2)
    assert h-k+g == sum((d-j+1)*(d+j+2)//2 for j in range(1, r+1))
    matrix = nmod_mat(len(out)*(N+L), N*k, prime)
    H = 0
    for j in range(N+1):
        if j:
            H += pow(j, -1, prime)
        U = [1, j, j*j, int(j == N), 0]
        V = [3*H, 3*j*H-1, 3*j*j*H-2*j, 0, int(j == N)]
        for i in range(N):
            a = i+j
            if N <= a < N+m+1-L:
                continue
            block = a if a < N else a-m+L-1
            for c, v in enumerate(cols):
                for f, value in enumerate(zip(U, V)):
                    w = list(v)
                    w[f] += 1
                    row = block*len(out)+out.index(tuple(w))
                    for b, y in enumerate(value):
                        matrix[row, i*k+2*c+b] = y*comb(a, i)**3 % prime
    def rank(a, b):
        return nmod_mat(matrix.tolist()[a*len(out):b*len(out)], prime).rank()
    assert rank(0, N) == g*N
    assert rank(N, N+L) == h*L
    assert rank(0, N+L) <= g*N+h*L < k*N
    print(d, r, N, L, k*N, rank(0, N+L), matrix.rank())


for r in range(2, 14):
    d = 10*r+10
    B = [(d-j+1)*(d+j+2)//2 for j in range(1, r+1)]
    H = [(j+1)*comb(d-j+2, 2) for j in range(1, r+1)]
    for q in range(1, r):
        for indices in combinations(range(r), q):
            w = sum((j-i+1)*B[j] for i, j in enumerate(indices))
            assert w*sum(H) > sum(B)*sum(H[j] for j in indices)

for d, r in [(3, 2), (4, 2), (5, 3)]:
    check(d, r, 6, 1)

for x in [2, 3, 4, 8, 15, 32, 64, 128, 256, 512, 1024]:
    N = 4*x
    D = lcm(*range(1, N+1))
    F, G, H, term = 0, 0, 0, factorial(N)**3
    for j in range(N+1):
        if j:
            H += D//j
            term = term*x**3//j**3
        F += term
        G += term*H
    den = D*F//gcd(G, D*F)
    print(x, round(log(den)/(3*N*log(x)), 6), gcd(F, factorial(N)**3).bit_length())
