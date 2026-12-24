from fractions import Fraction as F
from math import gcd,prod
from flint import fmpz_mat, arb,ctx
def W(q,v):
    v=v%q
    if not v%2:
        v+=q
    return 2*sum((-1)**j*((v*(q+j))%(2*q)) for j in range(1,q))
def s(q,v):
    return sum((2*j-q)*(2*(v*j%q)-q) for j in range(1,q))
for q in range(3,102,2):
    units=[v for v in range(1,q) if gcd(v,q)==1]
    w={v:W(q,v) for v in units}
    for v in units:
        assert q*w[v]==s(q,v)-2*s(q,2*v)
        assert (w[v]-(q-1)*(v if v%2 else v+q))%(4*q)==0
    assert fmpz_mat([[w[a*b%q] for b in units] for a in units]).rank()*2==len(units)
    assert w[2]==(-2 if q%4==3 else 2*(q-1))
for n in range(1,16):
    x=[F(1,3**(4*n+2+4*j)) for j in range(n+1)]
    D=prod(81**i-1 for i in range(1,n+1))
    c=[prod(b/(b-a) for b in x if b!=a) for a in x]
    assert sum(c)==1 and all((D*b).denominator==1 for b in c)
    for u in (1,3,61):
        assert sum(b*u*a/(1+u*a) for a,b in zip(x,c))==prod(u*a/(1+u*a) for a in x)
    if n<=2:
        with ctx.workprec(260):
            def beta(q):
                return q*arb.pi().log()-arb(2).log()+4*q*sum((-1)**j*(arb(q+j)/(2*q)).lgamma() for j in range(1,q))
            e=D*arb.const_euler()-sum(int(D*b)*beta(3**(2*n+1+2*j)) for j,b in enumerate(c))
            assert e>0
            print('n',n,'positive error',e.str(14))
print('50 rank tests, 45 interpolation identities passed')
