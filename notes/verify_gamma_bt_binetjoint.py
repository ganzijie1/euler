"""Compare exact differences with the normalized integral and scaled matrix."""
from fractions import Fraction as F
from math import comb, factorial, prod
import mpmath as mp
import numpy as np
from scipy.special import roots_genlaguerre


def compare():
    mp.mp.dps = 40
    d, a, ell = 4, 16, 12
    H = [F(0)]
    for i in range(1, 6*(a+ell)+1):
        H.append(H[-1]+F(1, i))

    def h(i):
        return H[i]-F(1, 2*i)

    def phase(t):
        return mp.im(1/prod(1-1j*t/i for i in range(a, a+ell+1)))

    for r in (d, d+2, d+4):
        B = (mp.mpf(factorial(ell))/prod(range(a, a+ell+1))
             *2*factorial(r)/(2*mp.pi)**(r+1))
        for j in range(1, 4):
            y = sum((-1)**(ell-b)*comb(ell, b)*(a+b)**r*
                    (h(2*j*(a+b))-h(j*(a+b))) for b in range(ell+1))
            exact = mp.mpf(y.numerator)/y.denominator/B*j**(r+1)
            def integrand(x):
                t = x/(2*mp.pi*j)
                return ((phase(t)-phase(t/2)/2**(r+1))*x**r
                        /mp.expm1(x)/factorial(r))
            val = mp.quad(integrand, [0, 1, 10, mp.inf])
            assert abs(val-(-1)**(ell+r//2)*exact) < mp.mpf('1e-30')
    print("9 integral comparisons passed")


def convergence(d):
    ell, a = 40*d, 4*d*d
    nodes = np.arange(a, a+ell+1)
    A = np.zeros((3, 3))
    target = A.copy()
    for b in range(3):
        r = d+2*b
        x, w = roots_genlaguerre(40, r)
        for j in range(1, 4):
            def phase(t):
                return np.exp(-np.log1p(-1j*t[:, None]/nodes).sum(axis=1)).imag
            t = x/(2*np.pi*j)
            u = (phase(t)-phase(t/2)/2**(r+1))/(1-np.exp(-x))
            A[j-1, b] = w@u/w.sum()/j**(2*b)
            target[j-1, b] = np.sin(40/(8*np.pi*j))/j**(2*b)
    print(d, "max error", np.max(abs(A-target)), "det", np.linalg.det(A))


if __name__ == "__main__":
    compare()
    for d in (24, 48, 96, 160):
        convergence(d)
