"""Exact checks of Newton rounding and dyadic cancellation."""
import sympy as sp
from flint import arb, ctx


X = sp.Symbol('X')


def value(poly, x):
    return int(poly.eval(x))


def kernel(poly, K, t):
    return sum(poly.nth(i)*t**2/(4**(K-i)+t**2) for i in range(poly.degree()+1))


def build(K,L):
    # The orthogonal basis obeys (j+1)P_{j+1}=2tP_j-jP_{j-1}.
    prev,cur = 0,1
    total = 0
    for j in range(2*L+1):
        total += sp.sympify(cur).subs(X,0)*cur
        prev,cur = cur,sp.expand((2*X*cur-j*prev)/(j+1))
    R = sp.Poly((total/total.subs(X,0))**2,X)
    a = next(q for q in range(1,18,2) if (q-1-3*K)%9==0)
    base = sp.Poly((X-1)**2,X)
    W = sp.Poly(1+K*(X-1),X)+base*((a-1-3*K)//9)
    real = W
    for j in range(2,2*L+2):
        base *= sp.Poly(X-4**(j-1),X)
        target = (-1)**(j-1)*a*4**(K*(j-1))*R.nth(2*j-2)
        b = (target-real.eval(4**j))/base.eval(4**j)
        real += b*base
        W += sp.floor(b+sp.Rational(1,2))*base
        assert real.eval(4**j)==target
    assert W.domain==sp.ZZ and value(W,1)==1 and value(W.diff(),1)==K
    assert value(W,4)==a and value(W,0)%2
    return W


def signed(W,K):
    half = arb(1)/2
    ans = arb(0)
    for i in range(W.degree()+1):
        n = arb(2)**(K-i)
        num,den = W.nth(i).as_numer_denom()
        ans += arb(int(num))/int(den)*(n.log()-n.digamma()-half/n)
    return ans


def check(K,L):
    ctx.prec = 6*K*K
    W = build(K,L)
    j = K//2
    V = sp.Poly((X-1)*sp.prod(X-4**i for i in range(j)),X)
    for t in (sp.Rational(1,3),sp.Integer(2),sp.Integer(2)**(K-j)):
        z = t*t/4**K
        closed = (-1)**(j-1)*V.eval(4**j)*z**j*(1-3*4**j*z/(4**j-1))
        closed /= sp.prod(1+4**i*z for i in range(j+2))
        assert kernel(V,K,t)==closed
    before,step = signed(W,K),signed(V,K)
    assert before>0 and step*(-1)**(j-1)>0
    for sign in (1,-1):
        m = int(((sign*abs(step)*3/2-before)/step+arb(1)/2).floor().unique_fmpz())
        final = W+m*V
        assert value(final,0)%2 and value(final,1)==1 and value(final.diff(),1)==K
        assert abs(step)<sign*signed(final,K)<2*abs(step)
    print(K,L,"base log2",float(before.log()/arb(2).log()),
          "step log2",float(abs(step).log()/arb(2).log()))


if __name__=="__main__":
    for K,L in ((16,2),(27,3),(48,3),(64,4)):
        check(K,L)
