"""Exact partial fractions of the fifth forward difference."""
import sympy as s
from math import comb

n,z=s.symbols("n z")
w=lambda a:(60*a*a+6)*(240*a*a+6)
def shift(j):
    return sum(-1/(4*(n+i)*(n+i+1)*(2*n+2*i+1)) for i in range(j))

f=sum((-1)**(5-j)*comb(5,j)*w(n+j)*shift(j) for j in range(6))
p=-9*(z+1)*(z**4+896*z**3+7806*z**2+896*z+1)
q=9*(77*z**4+3892*z**3+11262*z**2+3892*z+77)
g=sum(s.expand(p).coeff(z,j)/(n+j)+2*s.expand(q).coeff(z,j)/(2*n+2*j+1) for j in range(6))
assert s.cancel(f-g)==0
det=2*z*(p*s.diff(q,z)-q*s.diff(p,z))+p*q
print(s.factor(det))
assert det.subs(z,0)!=0
