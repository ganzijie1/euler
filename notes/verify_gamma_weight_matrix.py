"""Exact Laurent matrix and local moment checks."""
from math import prod, factorial
from fractions import Fraction
import sympy as s

primes=(2,3,5,7)
X=s.symbols('a b c d')
def x(k):
    return s.prod(t**s.factorint(k).get(p,0) for p,t in zip(primes,X))
def split(f):
    row=[]
    for t in X:
        g=f.subs(t,1)
        row.append(s.cancel((f-g)/(t-1)))
        f=g
    assert f==0
    return row
C=range(2,11)
M=s.Matrix([[(k-1)*x(k)]+split(sum(x(k)-x(j) for j in range(1,k)))+
            split(k*(x(k)-1)) for k in C]).T
M0=M.subs(dict.fromkeys(X,1))
assert M0.det()==210
assert list(M0.inv()[:,0])==[12,2,-4,-4,2,0,-1,-1,2]
w=M.adjugate(method='domain-ge')[:,0]
D=M.det(method='domain-ge')
assert all(s.expand(j)==0 for j in M*w-s.Matrix([D]+[0]*8))
assert D.subs(dict(zip(X,primes)))==0
assert s.prod(Fraction(k**(k-1),factorial(k-1))**u for k,u in zip(C,[19,-11,-7,1,4]))==1
print('Polynomial and determinant checks passed')

def logunit(a,p,h):
    mod=p**h
    y=pow(a,p-1,mod)-1
    return sum((-1)**(j+1)*pow(y,j,mod)*pow(j*(p-1),-1,mod) for j in range(1,h))%mod
for p in (11,13,17,19):
    for m in (1,2,3):
        N=p**m
        for c in C:
            left=sum((c*a//N)*pow(a,-1,N) for a in range(1,N) if a%p)
            rhs=c*(p-1)*(logunit(c,p,m+1)//p)
            assert (left-rhs)%N==0
print('108 local checks passed')
