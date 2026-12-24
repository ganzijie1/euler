"""Check the contour identities by rational residues on the complementary side."""
from flint import fmpq_poly as P, fmpq as Q
from random import Random
from math import prod
rng = Random(577)
z = P([0,1])
def check(m):
    n = 2*m+2
    b = [rng.randint(-500,500) for i in range(m+1)]
    c = [rng.randint(-500,500) for i in range(m+1)]+[0]
    W = sum((b[i]+(z-i)*c[i])*prod(z-j for j in range(i))*prod((z-n-j)**2 for j in range(i+1,m+1)) for i in range(m+1))
    for i in range(m+1):
        d = prod(z-j for j in range(i))*prod((z-n-j)**2 for j in range(i,m+1))
        dp = d.derivative()
        for k in [0,1]:
            r = (W*z**k)%d
            ans = r[d.degree()-1]-sum(r(j)/dp(j) for j in range(i))
            assert ans==(c[i] if k==0 else b[i]+(2*n+i)*c[i]+c[i+1])
if __name__=='__main__':
    for m in range(25):
        check(m)
    print('650 exact residue identities verified')
