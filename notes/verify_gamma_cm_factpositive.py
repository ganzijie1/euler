"""Rational linear algebra and numerical checks for positive J parameters."""
from sympy import Matrix,factorint
from mpmath import mp
mp.dps=50
primes=[2,3,5]
def vec(n):
    f=factorint(n)
    assert set(f).issubset(primes)
    return Matrix([f.get(p,0) for p in primes])
pairs=[(2,1),(3,1),(4,1),(5,1),(5,2),(6,1),(8,3),(9,1),(9,4),(10,1)]
rows=[]
for a,b in pairs:
    x,y=vec(a)-vec(b),vec(a)-vec(a-b)
    rows.append([1]+list(x+y)+[-x[i]*y[j]-(x[j]*y[i] if i<j else 0) for i in range(3) for j in range(i,3)])
A=Matrix(rows)
assert A.det()==-4
print('initial determinant',A.det())
print('coefficients for gamma log 2',list(A.inv()[1,:]))
def J(t):
    z=1-1/t
    return -z*mp.quad(lambda u:(1-mp.euler+mp.log(u))*mp.log(1+t*(1-u)/u),[0,1])
Y=[J(mp.mpf(a)/b)+J(mp.mpf(a)/(a-b)) for a,b in pairs]
for i,p in enumerate(primes):
    result=mp.fsum(mp.mpf(str(c.p))/int(c.q)*y for c,y in zip(A.inv()[i+1,:],Y))
    assert abs(result-mp.euler*mp.log(p))<mp.mpf('1e-43')
for k in [3,4,7,11,13]:
    y=1+mp.mpf(1)/k
    z=y-1
    def L(x):return J(1/(1-x))
    assert abs(2*L(z/y)-2*L(z)+L(z*z)+mp.log(y)**2-mp.euler*mp.log(y*(2-y)))<mp.mpf('1e-43')
