"""Rational interpolation, followed by certified signed Binet estimates."""
import sympy as sp
from flint import arb, ctx
from verify_gamma_bt_binetdyadicnorm import X, kernel, signed


def check(K, D, L, b):
    ctx.prec = 7*K*K
    p = sp.Poly(sp.prod((X-4**i)/sp.Integer(1-4**i) for i in range(1,D)),X)
    w = b*p*sp.Poly(1+(K-p.diff().eval(1))*(X-1),X)
    for t in [sp.Rational(1,2), sp.Integer(3)]:
        assert kernel(p,K,t)==sp.prod(t*t/(4**(K-i)+t*t) for i in range(D))
    assert w.eval(1)==b and w.diff().eval(1)==K*b and w.eval(4)==0
    assert abs(signed(w,K)) < arb(4)**(-2*K)
    prev,cur,total = 0,sp.Integer(1),0
    for j in range(2*L+1):
        total += cur.subs(X,0)*cur
        prev,cur = cur,sp.expand((2*X*cur-j*prev)/(j+1))
    r = sp.Poly((total/total.subs(X,0))**2,X)
    a = next(i for i in range(1,18,2) if (i-b*(1+3*K))%9==0)
    u = sp.Poly(0,X)
    v = sp.Poly((X-1)**2,X)
    for j in range(1,2*L+2):
        y = (-1)**(j-1)*a*4**(K*(j-1))*r.nth(2*j-2)
        u += (y-u.eval(4**j))/v.eval(4**j)*v
        v *= sp.Poly(X-4**j,X)
    target = w+u
    real = sp.Poly(b*(1+K*(X-1))+(a-b*(1+3*K))//9*(X-1)**2,X)
    out = real
    v = sp.Poly((X-1)**2,X)
    for j in range(2,D):
        v *= sp.Poly(X-4**(j-1),X)
        c = (target.eval(4**j)-real.eval(4**j))/v.eval(4**j)
        real += c*v
        out += sp.floor(c+sp.Rational(1,2))*v
    assert (real-target).is_zero and out.domain==sp.ZZ
    assert out.eval(1)==b and out.diff().eval(1)==K*b and out.eval(4)==a
    assert abs(signed(out,K)-signed(target,K))<arb(4)**(-2*K+5)
    j = K//2
    V = sp.Poly((X-1)*sp.prod(X-4**i for i in range(j)),X)
    step = signed(V,K)
    for s in [-1,1]:
        m = ((s*abs(step)*3/2-signed(out,K))/step+arb(1)/2).floor().unique_fmpz()
        final = out+int(m)*V
        assert final.eval(1)==b and final.diff().eval(1)==K*b and final.eval(0)%2
        assert abs(step)<s*signed(final,K)<2*abs(step)
    print(K,D,b.bit_length(),a,float(abs(step).log()/arb(2).log()))


if __name__=="__main__":
    for K,D,L in [(32,24,3),(48,38,3),(64,53,4)]:
        check(K,D,L,2**(K*K-2*K*K.bit_length()-3*K)+K)
