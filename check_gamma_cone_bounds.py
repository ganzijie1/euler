"""Exact separation from the log-moment cone using rational functions."""
from fractions import Fraction as F
from math import factorial
import numpy as np
import sympy as sp
from flint import arb, arb_mat, ctx
from scipy.optimize import linprog

x = sp.Symbol("x")
ctx.prec = 200


def approx(n, side):
    # Each coefficient pair multiplies 1, log x, both times x^j/j!.
    y = np.linspace(-22, 9, 18000)
    powers = np.array([np.exp(j*y)/factorial(j) for j in range(n+1)]).T
    matrix = np.column_stack((powers, powers*y[:,None]))
    scales = matrix[:,:n+1].sum(axis=1)
    h = np.cumsum([0]+[1/j for j in range(1,n+1)])
    res = linprog(np.r_[np.ones(n+1),h], A_ub=-matrix/scales[:,None],
                  b_ub=np.zeros(len(y)), A_eq=[np.r_[np.zeros(n+1),np.ones(n+1)]],
                  b_eq=[side], bounds=[(None,None)]*(n+1)+[(None,0)]+[(None,None)]*(n-1)+[(0,None)],method='highs',
                  options=dict(primal_feasibility_tolerance=1e-9))
    assert res.success
    return [F(round(v*10**14),10**14) for v in res.x]


def value(poly, t):
    a = arb(0)
    for z in poly.all_coeffs():
        a = a*t+arb(int(z.p))/int(z.q)
    return a


def verify(q,p):
    Q,P = [sp.Poly(sum(sp.Rational(v.numerator,v.denominator)*x**i/factorial(i)
                       for i,v in enumerate(row)),x) for row in (q,p)]
    if P.eval(0)>0 or (P.degree()>=Q.degree() and P.LC()<0) or P.gcd(Q).degree()>0:
        return False
    if P.eval(0)==0 and Q.eval(0)<=0:
        return False
    if Q.degree()>P.degree() and Q.LC()<0:
        return False
    crit = P*P+sp.Poly(x,x)*(Q.diff()*P-Q*P.diff())
    for poly in (P,crit):
        for (a,b),_ in poly.intervals(eps=sp.Rational(1,10**40)):
            if b<=0:
                continue
            assert a>0
            t = (arb(int(a.p))/int(a.q)).union(arb(int(b.p))/int(b.q))
            if not (value(Q,t)+value(P,t)*t.log()>0):
                return False
    return True


def bound(n,side):
    sol = approx(n,side)
    p = sol[n+1:]
    h = [sum((F(1,k) for k in range(1,j+1)),F(0)) for j in range(n+1)]
    for power in range(13,1,-1):
        q = [v+F(1,10**power) for v in sol[:n+1]]
        if verify(q,p):
            assert sum(p)*side>0
            return (sum(q)+sum(a*b for a,b in zip(h,p)))/sum(p)
    raise ValueError((n,side,sol))


def interior(n,b,logs,endpoint):
    cols = []
    for log in logs:
        t = arb(log)/10**6
        u = [t.exp()**j/factorial(j) for j in range(n+1)]
        cols.append(u+[t*y for y in u])
    vector = [0]*(2*n+2)
    vector[n+1 if endpoint<0 else -1] = endpoint
    cols.append(vector)
    H = [arb(0)]
    for j in range(1,n+1):
        H.append(H[-1]+arb(1)/j)
    target = arb_mat([[1]]*(n+1)+[[z-arb(b.numerator)/b.denominator] for z in H])
    weights = arb_mat(cols).transpose().solve(target)
    assert all(weights[i,0]>0 for i in range(2*n+2))


if __name__ == '__main__':
    from check_gamma_rational_cone import witness
    assert witness(1,F(1,2),20)
    interior(2,F(3,5),[-962995,-700672,-394628,802829,1121017],-1)
    assert witness(3,F(15,26),20)
    interior(4,F(15,26),[-2898843,-2541792,-647235,-380054,411773,691099,931562,1786541,1898271],1)
    for n,d in [(2,5),(3,26),(4,26)]:
        lo,hi = bound(n,-1),bound(n,1)
        assert all((lo*k).__floor__()+1 >= hi*k for k in range(1,d))
        print(n,float(lo),float(hi),'min denominator',d)
