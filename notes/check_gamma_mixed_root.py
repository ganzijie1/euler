"""Rational local polynomials and independent interval checks."""
from flint import arb, ctx
from sympy import symbols, expand, Poly, Rational


def check():
    x,k,t=symbols('x k t')
    j=(1+k+t)/(x+1)+(-k-2*t)/(x+4)+t/(x+16)
    poly=Poly((j*(x+1)*(x+4)*(x+16)).cancel(),x)
    disc=poly.discriminant()
    assert expand(disc-(28+3*k-9*t)**2+640+240*k)==0
    assert expand(disc.subs(t,-2*k))==441*k**2+936*k+144
    assert expand(disc.subs(t,-6*k))==3249*k**2+2952*k+144
    h=[Rational(0)]
    for i in range(1,8193):
        h.append(h[-1]+Rational(1,i))
    groups=[]
    for s in range(5,10):
        for i in range(4):
            m=2**(s+i-1)
            a,b,c=h[m],h[2*m],h[4*m]
            u=((k+i)*(b-a)-a)/(a-2*b+c)
            e=Poly(disc.subs(k,k+i).subs(t,u),k)
            assert e.discriminant()>0
            assert all(e.gcd(other).degree()==0 for other in groups)
            groups.append(e)
    ctx.prec=300
    for k0 in range(4,36):
        m=2**k0
        def g(j):
            return arb(j+1).digamma()+arb.const_euler()-arb(1)/(2*j)
        u=(arb.const_euler()-(k0+1)*g(m)+k0*g(2*m))/(g(m)-2*g(2*m)+g(4*m))
        b=20+3*k0-9*u
        c=64+48*k0+36*u
        root=-2*c*m*m/(b+(b*b-4*c).sqrt())
        assert c<0 and root>0
        assert abs(root-arb(1)/10)<arb(1)/(m*m)
    print('20 disjoint quadratic factors and 32 interval checks')


if __name__=='__main__':
    check()
