"""Search for small positive logarithmic integrals, certify by exact roots."""
from fractions import Fraction
from math import factorial
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
import sympy as sp

x = sp.Symbol('x')


def search(n, integral=True):
    indices = np.arange(n+1)
    factorials = [factorial(j) for j in indices]
    H = [Fraction()]
    for j in range(1, n+1):
        H.append(H[-1]+Fraction(1, j))
    proj = [1+int(j)*h for j, h in zip(indices,H)]
    z = np.r_[np.linspace(.01, 4, 60), np.geomspace(4, 80, 120)]
    F = np.array([z**j/factorials[j] for j in indices]).T
    F /= F.max(axis=1)[:,None]
    rows = list(F) + [indices, np.ones(n+1)]
    lower = [0]*len(z)+[1,1]
    upper = [np.inf]*len(z)+[6,20]
    target = np.array(proj, dtype=float)-np.euler_gamma*indices
    if integral:
        rows = [np.r_[row,0] for row in rows]+[np.r_[np.array(proj,dtype=float), -1]]
        lower.append(0)
        upper.append(0)
        target = np.r_[target,0]
    result = milp(target, integrality=1, bounds=Bounds(-300,300),
                  constraints=LinearConstraint(rows,lower,upper), options={'time_limit':2})
    if result.x is None:
        return
    a = [int(round(t)) for t in result.x[:n+1]]
    A = sum(i*h for i,h in zip(a,proj))
    B = sum(i*j for j,i in enumerate(a))
    poly = sp.Poly(sum(i*x**j/factorials[j] for j,i in enumerate(a)), x)
    valid = poly.LC()>0 and all(right<=0 or m%2==0
                               for (left,right),m in poly.intervals())
    print(n, integral, a, A, B, round(float(A)-np.euler_gamma*B,8), valid, flush=True)


if __name__ == '__main__':
    for n in range(2,13):
        for integral in (True, False):
            search(n, integral)
