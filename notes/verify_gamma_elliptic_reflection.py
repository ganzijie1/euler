"""Check the first nonzero terms of the reflection and the Wronskian."""
from flint import fmpz_poly as Poly
from math import comb


def check(p, r):
    x = Poly([0,1])
    one = Poly([1])
    def poly(n):
        m = (p**n-1)//2
        mod = p**(r+2)
        return Poly([comb(2*j,j)**2*pow(16,-j,mod)%mod for j in range(m+1)])
    def parts(f):
        g = f(one-x)
        return g-(-1)**f.degree()*f, x*(one-x)*(f*g.derivative()-g*f.derivative())
    lo = poly(r-1)
    d,w = parts(poly(r))
    d1,w1 = parts(poly(1))
    t = x**(p**(r-1))
    sign = (-1)**lo.degree()
    assert all(int(v)%p**3==0 for v in (d-sign*lo*d1(t)).coeffs())
    assert all(int(v)%p**(r+2)==0 for v in (w-sign*p**(r-1)*w1(t)).coeffs())
    for f,n in [(d,2),(w,r+1)]:
        assert all(int(v)%p**n==0 for v in f.coeffs())
        assert any(int(v)%p**(n+1) for v in f.coeffs())
    j = 2*p**(r-1)
    m = p**(r+2)
    y = sum(int(w[i])*comb(i,j)*pow(2,j-i,m) for i in range(j,w.degree()+1))
    assert y % m and not y % (m//p)


if __name__=='__main__':
    cases = [(p,r) for p in (3,5,7,11,13,17,19,23,29,31,37,41,43) for r in range(1,8) if p**r <= 2500]
    for case in cases:
        check(*case)
    print(len(cases), 'coefficient checks passed')
