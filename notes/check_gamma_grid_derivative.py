"""Integer polynomial exactness and rigorous log-Gamma interval tests."""
from math import factorial, lcm
from flint import arb, ctx


def check(m):
    q=lcm(*range(1,2*m+1))
    ctx.prec=(2*m+6)*q.bit_length()+100
    coeff=[]
    for j in range(1,m+1):
        a,r=divmod((-1)**(j-1)*q*factorial(m)**2,
                   j*factorial(m-j)*factorial(m+j))
        assert not r
        coeff.append((j,a))
    for k in range(1,2*m+1):
        assert sum(a*(j**k-(-j)**k) for j,a in coeff)==(q if k==1 else 0)
    v=sum(a*((1-arb(j)/q).lgamma()-(1+arb(j)/q).lgamma()) for j,a in coeff)
    err=(-1)**(m+1)*(v-arb.const_euler())
    lower=arb(factorial(m)**2)*arb(2*m+1).zeta()/((2*m+1)*q**(2*m))
    upper=lower/(1-(arb(m)/q)**2)**m
    assert 0<lower<err<upper
    if m>=4:
        double=sum(a*((1-2*arb(j)/q).lgamma()-(1+2*arb(j)/q).lgamma())
                   for j,a in coeff)
        rational=sum(a*((1+arb(j)/q)/(1-arb(j)/q)).log() for j,a in coeff)
        base=lower/arb(2*m+1).zeta()
        sign=(-1)**(m+1)
        assert base<sign*(rational-1)<base/(1-(arb(m)/q)**2)**m
        leading=2**(2*m+1)*lower
        assert leading<sign*(double-2*arb.const_euler())<leading/(1-(2*arb(m)/q)**2)**m
        comparison=sign*(rational+double-2*v-1)
        assert leading/2<comparison<leading*2
    print(m,q,float(err.log()/arb(10).log()),flush=True)


if __name__=='__main__':
    for m in (1,2,3,4,6,8,10,12,16,20,24):
        check(m)
