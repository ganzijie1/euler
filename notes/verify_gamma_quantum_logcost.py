"""Rational Gram determinants of powers and logarithms."""
from math import factorial, comb
from sympy import Matrix, Rational


def gram(a, b):
    u, i = a
    v, j = b
    return Rational((-1)**(i+j)*factorial(i+j), (1+u+v)**(i+j+1))


def check(k, nmax):
    indices = [(0, i) for i in range(k)]+[(j, 0) for j in range(1, nmax+1)]
    matrix = Matrix([[gram(a, b) for b in indices] for a in indices])
    lower, diag = matrix.LDLdecomposition(hermitian=False)
    assert lower*diag*lower.T == matrix
    for j in range(k):
        assert diag[j, j] == factorial(j)**2
    for n in range(1, nmax+1):
        value = Rational(n, n+1)**(2*k-2)/((2*n+1)*comb(2*n, n)**2)
        assert diag[k+n-1,k+n-1] == value


if __name__ == '__main__':
    for k in range(1, 13):
        check(k, 16)
    print('192 power and 78 logarithmic squared distances passed')

