from fractions import Fraction as F
from math import comb, factorial, prod
from sympy import primerange

H = [F(0)]
for i in range(1,1001):
    H.append(H[-1]+F(1,i))

def verify(D,B,c):
    d = len(c)
    def A(z):
        return sum(v*prod(z+h for h in range(1,i))*(factorial(D-i-1)//factorial(D-d-1))
                   for i,v in enumerate(c,1))
    t = sum(v*(-1)**j*comb(D-i,j)*H[B*(i+j)] for i,v in enumerate(c,1) for j in range(D-i+1))
    beta = lambda z: A(z)*factorial(D-d-1)/prod(z+h for h in range(1,D))
    assert t == -sum(beta(F(r,B)) for r in range(1,B+1))/B
    m = 0
    for p in primerange(B*D//2+1,B*D+1):
        v = A(F(p%B,B))
        assert (t.denominator%p!=0)==(v.numerator%p==0)
        m += 1
    return m

tests = 0
for D in range(6,43):
    for B in range(2,16):
        tests += verify(D,B,[(-1)**i*(i+3) for i in range((D-1)//2)])
        tests += verify(D,B,[-B-1,B*(D-2)])
print(tests,'prime checks')
