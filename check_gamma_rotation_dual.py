import numpy as np
from scipy.optimize import linprog
from sympy import Matrix, Rational, factorint, primerange


def certify(n,b,l):
    primes = list(primerange(2,12*n+1))
    v, h = [], []
    harmonic = 0
    for i in range(1,12*n+1):
        harmonic += Rational(1,i)
        if i >= n:
            factors = factorint(i)
            v.append([int(factors.get(p,0)) for p in primes])
            h.append(b*(harmonic-Rational(1,2*i))-l)
    size = len(primes)+1
    a = Matrix([row+[-1] for row in v]+[[-x for x in row]+[-1] for row in v])
    rhs = Matrix([-x for x in h]+h)
    c = Matrix([0]*(size-1)+[1])
    result = linprog(list(map(int,c)), A_ub=np.array(a,float), b_ub=np.array(rhs,float).ravel(),
                     bounds=(None,None),method='highs-ds')
    assert result.success
    active = list(map(int,np.where(result.slack<1e-9)[0]))
    eq = a[active,:]
    target = rhs[active,:]
    values = eq.col_join(Matrix.eye(size))
    constants = target.col_join(Matrix.zeros(size,1))
    # Include free variables set to zero in the numerical basis first.
    order = list(range(len(active))) + [len(active)+int(i) for i in np.argsort(abs(result.x))]
    pivots = values[order,:].T.rref()[1]
    basis = [order[i] for i in pivots]
    x = values[basis,:].inv()*constants[basis,:]
    assert all(t>=0 for t in rhs-a*x)
    support = list(map(int,np.where(result.ineqlin.marginals < -1e-10)[0]))
    dual = a[support,:].T.gauss_jordan_solve(-c)[0]
    assert all(t>=0 for t in dual) and -(dual.T*rhs[support,:])[0]==x[-1]
    print(n,b,l,round(float(x[-1])*n*n,7),[n+i%len(h) for i in support],flush=True)


if __name__=='__main__':
    for n in [4,8,12,16,24,32]:
        for b,l in [(7,4),(26,15)]:
            certify(n,b,l)
