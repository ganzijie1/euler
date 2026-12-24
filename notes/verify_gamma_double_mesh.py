"""Exact checks for the rational correction steps and polynomial relations."""
from math import gcd, lcm
from fractions import Fraction as Q
from sympy import Matrix, Poly, Symbol, cancel, prod

def d(x):
    return (10*(x+1)**2-1)/(4*x*(x+1)**2*(x+2)*(2*x+1)**2*(2*x+3)**2)

def h(x):
    return 2/(x**2*(x+1)*(x+2)**2)

def check_steps(f,L,R,den):
    values=[f(Q(i)) for i in range(L,R+1)]
    assert lcm(*(v.denominator for v in values))==den
    assert gcd(*(v.numerator for v in values))==1

for t in range(4,130):
    check_steps(d,t,2*t,lcm(*range(1,4*t+4))**2)
    check_steps(h,t,4*t,2*lcm(*range(1,4*t+3))**2)

x=Symbol('x')
fs=[h(x),h(2*x),h(2*x+1),h(2*x+2)]
common=prod((2*x+i)**2 for i in range(5))
for k in (1,2):
    A=Matrix([Poly(cancel(f*common)*x**j,x).all_coeffs()[::-1]+[0]*(k-j) for f in fs for j in range(k+1)])
    assert A.rank()==6+k
assert cancel(fs[0]-(4+8*x)*fs[1]+(12+8*x)*fs[3])==0
p=1000003
pairs=[(1,0),(1,1)]+[(2,i) for i in range(5)]
def residue(r):
    return r.numerator*pow(r.denominator,-1,p)%p
A=Matrix([[residue(d(Q(m*t+i))*t**j) for m,i in pairs for j in range(3)] for t in range(1,22)])
assert A.det()%p==599785
print('252 rational steps, both ranks, linear relation and cubic certificate verified.')
