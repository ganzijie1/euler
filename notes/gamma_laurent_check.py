"""Exact checks for the centers obtained by cancelling all scale moments."""
from math import comb, factorial
from flint import fmpq, fmpq_poly, arb, ctx
import sympy as sy


def verify_center(n, m):
    p = fmpq_poly([fmpq((-1)**i*comb(n, i), factorial(i)*comb(m+i, i))
                   for i in range(n+1)])
    w = p*p
    h = lambda r: sum((fmpq(1, j) for j in range(1, r+1)), fmpq(0))
    half = h(m-1)+sum(w[a]*factorial(a-1)*comb(m+a-1, a) for a in range(1, 2*n+1))
    rem = half-h(m-1)+h(2*n)
    assert 0 <= rem <= fmpq(2, m)
    if n <= 24:
        exp = sum(fmpq(comb(n,i)*comb(n,j), (i+j)*comb(2*n,i+j)*comb(m+max(i,j),m))
                  for i in range(n+1) for j in range(n+1) if i+j)
        assert exp == rem
    return half


def verify_expansion():
    t, x = sy.symbols('t x', positive=True)
    def falling(y, j):
        return sy.prod(y-i*t for i in range(j))
    def probability(i, j):
        return sy.binomial(i+j,i)/(i+j)*falling(1,i)*falling(1,j)/falling(2,i+j)
    terms = []
    for h in range(1,4):
        z = sum(probability(i,j) for i in range(h+1) for j in range(h+1) if max(i,j)==h)
        terms.append(sy.series(z, t, 0, 4-h).removeO())
    u, v = 4*t/(x-3*t), 4*t/(1-t)
    expr = sy.log(1-3*t/x)-sy.log(1-t)-u/2-u*u/12-v/4+v*v/48
    for j, a in enumerate(terms, 1):
        expr += a.subs(t,v)*factorial(j)*u**j/sy.prod(1+i*u for i in range(1,j+1))
    target = t**2*(13/x**2+12/x-1)/6+t**3*(6/x+10/x**2+4/x**3)
    assert sy.simplify(sy.series(expr-target,t,0,4).removeO()) == 0
    g = lambda z: (z**3-1)/(z**2+1)
    diff = g(x*t)-t*g(x)-g(t)
    claimed = -t*(x-1)*(t-1)*(x*t-1)*(x*x*t*t+x*x*t+x*x+x*t+x+1)
    assert sy.cancel(diff-claimed/((x*x+1)*(t*t+1)*(x*x*t*t+1))) == 0


if __name__ == '__main__':
    verify_expansion()
    for n in range(1, 25):
        for m in [1, 2, n, n+1, 3*n]:
            verify_center(n, m)
    with ctx.workprec(160):
        theta = 2*(arb.const_euler()/2).exp()
        a = (13/theta+12-theta)/6
        assert arb('2.36') < a < arb('2.38')
        print('centers, Taylor coefficients and spacing factor verified', a.str(14))
