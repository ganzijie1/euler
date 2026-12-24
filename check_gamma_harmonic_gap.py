"""Exact checks of normality and the adjacent Padé identity."""
from flint import fmpq as Q, fmpq_mat as Mat, fmpq_poly as Poly
from sympy import bernoulli, primerange


def check_prime(p):
    def coefficient(i):
        if i == 1:
            return Q(1, 2)
        b = bernoulli(i)
        return -Q(int(b.p), i * int(b.q))
    for j in range(1, 2*p-2):
        x = 2*coefficient(j)
        if j % 2 == 0:
            x -= coefficient(j//2)
        y = p*x
        assert int(y.q) % p
        assert int(y.p) % p == ((-2*int(y.q)) % p if j == p-1 else 0)


def check(k, depth=20):
    moments = [Q(1, 2)]
    for i in range(1, 2 * depth + 1):
        b = bernoulli(i+1)
        moments.append(-Q(int(b.p), int(b.q))/(i+1))
    moments = [u * (k+1-Q(k, 2**(i+1))) for i, u in enumerate(moments)]
    prev_v, prev_u, prev_b = Poly([1]), Poly([]), moments[0]
    for m in range(1, depth+1):
        matrix = Mat([moments[i:i+m] for i in range(m)])
        assert matrix.det()
        col = matrix.solve(Mat([[-moments[m+i]] for i in range(m)]))
        v = Poly([col[i, 0] for i in range(m)]+[1])
        u = Poly([sum(v[i]*moments[i-j-1] for i in range(j+1, m+1))
                  for j in range(m)])
        b = sum(v[i]*moments[i+m] for i in range(m+1))
        assert b and prev_v*u-prev_u*v == Poly([prev_b])
        prev_v, prev_u, prev_b = v, u, b


if __name__ == '__main__':
    for k in (0, 1, 2, 10, 100, 1000):
        check(k)
    print("120 exact Pade checks passed")
    for p in primerange(5, 500):
        check_prime(p)
    print("prime anti-diagonals checked through 499")
