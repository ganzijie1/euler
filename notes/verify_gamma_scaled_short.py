"""Short denominators and rigorous finite distance checks for Euler-Gompertz."""
from flint import arb, ctx
from fractions import Fraction as F
from math import comb, factorial, gcd, lcm

ctx.prec=8192
G=arb(1).exp()*arb(1).expint(1)
H=F(0)
prefix=F(0)
exp_prefix=0
maxima=[(0,0),(0,0)]
for n in range(1,401):
    exp_prefix=exp_prefix*n+1
    H+=F(1,n)
    prefix=prefix*n+H
    assert (prefix-H*exp_prefix).denominator==1
    for m in (1,4,15,50):
        D=lcm(*range(n+1,n+m+1))
        assert comb(n+m,m)*lcm(*range(1,m+1))%D==0
        assert all(D%comb(n+j,j)==0 for j in range(1,m+1))
    for k,q in enumerate([1,H.denominator]):
        x=q*factorial(n)*G
        dist=abs(x-(x+arb(1)/2).floor())
        assert dist>0
        v=-dist.log()/n
        if n>=20:
            assert v<1
            maxima[k]=max(maxima[k],(float(v),n))
print('400 prefix identities, 1600 denominator tests, 800 distances')
print(maxima)
