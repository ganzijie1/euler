from flint import fmpq_mat as Mat, fmpq
from sympy import symbols, Poly, cancel
from verify_gamma_bessel_five import P

def rows(n,r,d):
    F=[[int(i==j) for j in range(5)] for i in range(5)]
    for i in range(r-4):
        p=P(n+i)
        F.append([-sum(fmpq(p[k],p[-1])*F[i+k][j] for k in range(5)) for j in range(5)])
    return [[F[i][j]*n**k for i in range(r+1) for k in range(d+1)] for j in range(5)]

for r,d in [(5,9),(7,7),(9,6)]:
    M=Mat(sum([rows(n,r,d) for n in range(1,28)],[]))
    assert M.rank()==M.ncols()
    print(r,d,M.rank())
x=symbols('x')
f=(2*x+1)*(8*x*x+8*x-45)
a=P(x-3)+[0]
b=[0]+P(x-2)
coeffs=[Poly(cancel(((x+10)*i+(x-9)*j)/f),x) for i,j in zip(a,b)]
assert all(p.domain.is_ZZ and p.degree()<=8 for p in coeffs)
assert sum(abs(p.nth(8)) for p in coeffs)==3072
print('order six OK')

