"""Check cyclicity and the adjacent numerator identity exactly."""
from math import comb, factorial, gcd, lcm
from fractions import Fraction
import sympy as sp
from verify_gamma_ein_branch import values


def cyclic():
    x=sp.Symbol('x')
    M=sp.diag(-x*x,-x/2,x/2,-2*x*x,-x*x-x/2,-x*x+x/2,0)
    M[0,3:]=sp.Matrix([[2,-1,-1,0]])
    M[1,4]=M[2,5]=1
    M[1,6]=M[2,6]=-1
    R=sp.Matrix([[1,-1,-1,0,0,0,0]])
    for k in range(6):
        v=R[-1,:]
        R=R.col_join((x*v.diff(x)/2+v*M).expand())
    det=sp.Poly(R.det(method='domain-ge'),x)
    print('degrees:',min(j for j, in det.monoms()),det.degree())
    assert det.degree()==30 and det.nth(10)==-sp.Rational(3096,2048)
    assert all(not det.nth(j) for j in range(10))
    print('largest minor degree:',max(sp.degree(t,x) for t in R.adjugate(method='domain-ge')))


def numerators(N):
    u,v=1,3
    for n in range(1,N+1):
        assert gcd(u,v)==1
        if n<=50:
            assert v==sum(comb(2*n,2*j)*factorial(2*j)//factorial(j) for j in range(n+1))
        u,v=v,(8*n+3)*v-8*n*(2*n-1)*u
    print(N,'adjacent gcds verified')


if __name__=='__main__':
    cyclic()
    numerators(500)
    for r in (Fraction(0),Fraction(1,2),Fraction(7,13)):
        v=values(180,r)
        ratios=[]
        for n in range(40,181):
            d=lcm(*(z.denominator for z in v[n-40:n+1]))
            f=(2**n*factorial(2*n))//factorial(n)
            ratios.append(f//gcd(f,d))
        print(r,'largest missing factor',max(ratios))
