"""Finite checks for the Bernoulli distribution and Hermite-Padé systems."""
from math import comb
from sympy import Matrix, Rational, bernoulli


def check_distribution():
    count = 0
    for p in (5, 7, 11, 13):
        for b in range(1, 7):
            for k in range(2, 120):
                approx = sum(
                    comb(k, j) * p**j * sum(a**(k-j) for a in range(p))
                    * (bernoulli(j) if j != 1 else Rational(-1, 2))
                    for j in range(min(b, k)+1)
                )
                for q in (1, 2, 3):
                    assert (q**k * (approx - p*bernoulli(k))).p % p**b == 0
                    residue = int(k % (p-1) == 0)
                    assert (-q**k*p*bernoulli(k)-residue).p % p == 0
                    count += 1
    return count


def powers(weights, degree, order):
    base = [0] + [bernoulli(i)*sum(a*q**i for q, a in weights.items())/i
                  if i % 2 == 0 else 0 for i in range(1, order+1)]
    rows = [[1]+[0]*order]
    for _ in range(degree):
        rows.append([sum(base[i]*rows[-1][j-i] for i in range(2, j+1, 2))
                     for j in range(order+1)])
    return rows


def check_ranks():
    count = 0
    for weights in ({1: 1}, {1: -2, 2: 3}, {1: -4, 2: 3, 3: 2}):
        for d in range(1, 5):
            for n in (2, 4, 6, 8, 10, 12):
                order = (n+2)*(d+1)+4
                rows = powers(weights, d, order)
                # Eliminate the polynomial part before testing type I.
                for parity in (0, 1):
                    indices = range(parity, n+1, 2)
                    cols = [(i, a) for i in range(1, d+1) for a in indices]
                    steps = range(2-parity, 2*len(cols)+2-parity, 2)
                    m = Matrix([[rows[i][a+j] for i, a in cols] for j in steps])
                    assert m.det(method="domain-ge") != 0, (weights, d, n, parity)
                    # For type II use enough rows to cover both parities.
                    limit = len(indices)//d + d + 1
                    v = Matrix([[rows[i][a+j] for a in indices]
                                for i in range(1, d+1)
                                for j in range(2-parity, 2*limit+2-parity, 2)])
                    assert v.rank() == len(indices), (weights, d, n, parity)
                    count += 2
    return count


if __name__ == "__main__":
    print("distribution", check_distribution())
    print("matrix ranks", check_ranks())
