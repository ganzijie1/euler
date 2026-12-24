"""Find a finite subset numerically, then check all moments over Q."""
from fractions import Fraction as Q
from scipy.optimize import linprog
from sympy import Matrix
import numpy as np


def witness(n, b, h):
    assert h > n
    H = [Q(0)]
    for i in range(1, 14*h+n+1):
        H.append(H[-1]+Q(1, i))
    def col(a):
        u = Q(1)
        for j in range(n+1):
            yield u
            yield u*(H[a+j-1]-H[h-j-1])
            if j < n:
                u *= Q(a+j, (h-1-j)*(j+1))
    cols = [list(col(a)) for a in range(1,14*h+1)]
    y = [v for j in range(n+1) for v in (1,H[j]-b)]
    mat = np.asarray(cols, dtype=float).T
    res = linprog(np.zeros(len(cols)), A_eq=mat, b_eq=np.array(y,float), method='highs')
    if not res.success:
        return None
    ids = np.flatnonzero(res.x>0)
    if len(ids)!=len(y):
        return None
    A = Matrix([cols[i] for i in ids]).T
    weights = A.inv()*Matrix(y)
    if min(weights)<0:
        return None
    assert A*weights == Matrix(y) and sum(weights)==1
    return [int(i)+1 for i in ids]


if __name__ == "__main__":
    for n,b in [(1,Q(1,2)),(2,Q(4,7)),(3,Q(15,26)),(4,Q(71,123))]:
        for h in (20,50,100,200,400):
            ids = witness(n,b,h)
            if ids:
                print(n,b,h,ids)
                break
        else:
            print("not found",n,b)
