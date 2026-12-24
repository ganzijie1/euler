"""Rational minimum for the full nonnegative kernel on 2m nodes."""
from math import log, prod, factorial, isqrt
from sympy import primerange
from flint import fmpq as Q, fmpq_mat, arb, ctx


def check(m):
    assert m%20==0 and m>0
    h = 7*m//10
    d = (2*m-2-h)//2
    X = [i*(i+1) for i in range(1,2*m+1)]
    R = [2*Q.harmonic(i)-Q.harmonic(x) for i,x in enumerate(X,1)]
    a = [Q((-x)**h,prod(y-x for y in X if y!=x)) for x in X]
    mu = [sum(r*v*(-x)**k for r,v,x in zip(R,a,X)) for k in range(2*d+2)]
    def gram(n,shift):
        return fmpq_mat([[mu[i+j+shift] for j in range(n)] for i in range(n)])
    for n,shift in ((d+1,0),(d,1)):
        assert all(gram(k,shift).det()>0 for k in range(1,n+1))
    sol = gram(d,1).solve(fmpq_mat([[-mu[d+1+i]] for i in range(d)]))
    q = [sol[i,0] for i in range(d)]+[Q(1)]
    assert all(sum(c*mu[i+j+1] for j,c in enumerate(q))==0 for i in range(d))
    value = sum(c*mu[d+1+j] for j,c in enumerate(q))
    w = [-x*v*sum(c*(-x)**j for j,c in enumerate(q))**2 for x,v in zip(X,a)]
    assert sum(w)==1 and sum(r*v for r,v in zip(R,w))==value
    grid = X[m-1:]
    old = sum(r*Q(x**h*(x+7*m*m//100)**(m-h),prod(x-y for y in grid if y!=x))
              for r,x in zip(R[m-1:],grid))
    assert value<old
    rounded = q[:]
    loss = Q(0)
    for n in reversed(range(d)):
        delta = Q((rounded[n]+Q(1,2)).floor())-rounded[n]
        lower = [Q(1)]
        if n:
            v = gram(n,1).solve(fmpq_mat([[-mu[n+1+i]] for i in range(n)]))
            lower = [v[i,0] for i in range(n)]+lower
        loss += delta**2*sum(c*mu[n+1+i] for i,c in enumerate(lower))
        for i,c in enumerate(lower):
            rounded[i] += delta*c
    assert all(c.q==1 for c in rounded)
    integer_rule = sum(-x*v*r*sum(c*(-x)**j for j,c in enumerate(rounded))**2
                       for x,v,r in zip(X,a,R))
    assert integer_rule==value+loss and loss>=0
    cut = isqrt(4*m+1)+1
    common = factorial(4*m+1)
    bands = []
    for i in range(2*m,cut,-1):
        primes = list(primerange(X[i-2]+1,X[i-1]+1))
        P = prod(primes)
        assert X[i-2]>4*m+1
        scale = common//factorial(2*i+1)
        E = sum(r*Q(-x,scale*prod(y-x for y in X[:i] if y!=x))
                for x,r in zip(X[:i],R))
        bands.append((primes,P,E))
    cost = sum(P*abs(E) for _,P,E in bands)
    extra = 1 << int((cost*(1<<(11*m))).floor()).bit_length()
    repaired = integer_rule
    for primes,P,E in bands:
        E /= extra
        u,v = P*repaired,P*E
        b = -int(u.p)*int(v.q)*pow(int(u.q)*int(v.p),-1,P)%P
        repaired += b*E
        assert all(int(repaired.q)%p for p in primes)
    assert all(int(repaired.q)%p for p in primerange(X[cut-1]+1,X[-1]+1))
    small = prod(p**max(k for k in range(X[-1].bit_length()+1) if p**k<=X[-1])
                 for p in primerange(2,X[cut-1]+1))
    assert (common*small*extra)%int(repaired.q)==0
    assert abs(repaired-integer_rule)<Q(1,1<<(11*m))
    with ctx.workprec(32*m):
        def rate(y):
            err = arb(y)-arb.const_euler()
            assert err>0
            return float(-err.log()/m)
        return (m,d,rate(old),rate(value),log(int(value.q))/m,
                rate(integer_rule),log(int(integer_rule.q))/m,
                float(arb(loss)/(arb(value)-arb.const_euler())),
                cut,rate(repaired),log(int(repaired.q))/m,extra.bit_length()-1)


if __name__ == "__main__":
    print(check(20))
