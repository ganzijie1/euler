"""Exact lower and upper Laguerre node tests, including singular matrices."""
from math import lcm
from flint import fmpq, fmpq_poly, fmpz_mat


def index(matrix):
    # det(tI + M) is real-rooted, so Descartes' rule is exact.
    signs = [v > 0 for v in (-matrix).charpoly().coeffs() if v]
    return sum(a != b for a, b in zip(signs, signs[1:]))


def nodes(n, alpha):
    # Monic Laguerre tridiagonal recurrence evaluated at one.
    # A trailing zero is omitted for a strict count.
    prev, current, sign, count = 0, 1, 1, 0
    for j in range(n):
        prev, current = current, (2*j+alpha)*current-j*(j+alpha)*prev
        if current:
            now = 1 if current > 0 else -1
            count += now != sign
            sign = now
    return count


def bounds(n):
    return nodes(n, 0), 1+nodes(n-1, 1)


def log_matrix(n, a, b):
    assert b > 0
    scale = lcm(b, *range(1, n))
    diagonal = [-a*(scale//b)]
    for j in range(1, n):
        diagonal.append(diagonal[-1]+scale//j)
    return fmpz_mat([[diagonal[i] if i == j else -(scale//abs(i-j))
                      for j in range(n)] for i in range(n)])


def log_index(n, a, b):
    return index(log_matrix(n, a, b))


def sign_witness(n, a, b):
    """True certifies a/b differs from gamma, using integers only."""
    lower, upper = bounds(n)
    return lower == upper and (-1)**lower*log_matrix(n, a, b).det() <= 0


def check_recurrence(last):
    prev, current = fmpq_poly([1]), fmpq_poly([0, -1])
    for n in range(1, last):
        derivative = current.derivative()
        rhs = n*n*current**2+current*(derivative.derivative()-derivative)-derivative**2
        following, remainder = divmod(rhs, n*n*prev)
        assert not remainder
        scale = lcm(*range(1, n+1))
        coefficients = log_matrix(n+1, 0, 1).charpoly().coeffs()
        expected = fmpq_poly([fmpq((-1)**(n+1)*int(c),scale**(n+1-i))
                              for i,c in enumerate(coefficients)])
        assert following == expected
        prev, current = current, following


if __name__ == "__main__":
    check_recurrence(24)
    for n in range(1, 25):
        lower, upper = bounds(n)
        assert lower <= upper <= lower+1
        assert lower == index(fmpz_mat([[2*i if i == j else
                                        -max(i,j) if abs(i-j) == 1 else 0
                                        for j in range(n)] for i in range(n)]))
    for a, b in [(-1,1), (0,1), (1,2), (2,3), (1,1), (2,1)]:
        for n in range(1, 65):
            lower, upper = bounds(n)
            value = log_index(n, a, b)
            if not lower <= value <= upper:
                print(a, b, n, lower, value, upper)
                break
    for a, b in [(0, 1), (1, 1), (1, 3), (3, 4)]:
        first = next(n for n in range(1, 161) if sign_witness(n, a, b))
        assert log_index(first, a, b) != bounds(first)[0]
        print("first sign witness", a, b, first)
