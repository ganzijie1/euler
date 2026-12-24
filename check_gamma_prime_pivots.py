"""Check the first nonzero coefficient of each prime logarithm."""
from math import comb
from sympy import primerange


def first(p, rows):
    for n, row in enumerate(rows):
        value = 0
        for k, coefficient in row.items():
            while k > 0 and k % p == 0:
                value += coefficient
                k //= p
        if value:
            return n


def examples():
    # The first pair cancels for every odd prime.
    for n in range(1500):
        yield {8*n+2: 1, 4*n+1: -1, 3*n+1: 1}


def steps():
    # F(z,t) = 1/(1-z(t+t^2))-1.
    row = {0: 1}
    yield {}
    for n in range(1, 310):
        row = {k: row.get(k-1, 0)+row.get(k-2, 0)
               for k in range(n, 2*n+1)}
        yield row


if __name__ == "__main__":
    count = 0
    sparse = list(examples())
    dense = list(steps())
    for p in primerange(5, 600):
        assert first(p, sparse) == ((1 if p % 3 == 1 else 2)*p-1)//3
        assert first(p, dense) == (p+1)//2
        count += 2
    print(count, "prime pivots checked")
    # log(n) - 2log(2n) + log(4n) is identically zero.
    weighted = [{}] + [{n: comb(2*n, n), 2*n: -2*comb(4*n, 2*n),
                         4*n: comb(8*n, 4*n)} for n in range(1, 600)]
    count = 0
    for p in primerange(3, 600):
        assert first(p, weighted) == p
        count += 1
    print(count, "weighted prime pivots checked")
