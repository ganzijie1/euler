"""Exact checks for the local derivative estimates and character Gram matrix."""
from fractions import Fraction as F
from math import factorial, lcm, gcd, prod
from sympy import factorint


def valuation(z,p):
    if not z:
        return float('inf')
    if isinstance(z,F):
        return valuation(z.numerator,p)-valuation(z.denominator,p)
    r=0
    while z%p==0:
        r+=1
        z//=p
    return r


def floorlog(n,p):
    r=0
    while n>=p:
        r+=1
        n//=p
    return r


def weights(m):
    q=lcm(*range(1,2*m+1))
    w=[]
    for j in range(1,m+1):
        a,r=divmod((-1)**(j-1)*q*factorial(m)**2,
                   j*factorial(m-j)*factorial(m+j))
        assert r==0
        w.append((j,a))
    return q,w


def local_test(m,p,s):
    q,w=weights(m)
    h=p*p
    u=p**(valuation(q,p)+s)
    x=F(u,q)
    target=2*m*s-valuation(q,p)-2-2*floorlog(2*m+1,p)
    # The term y H_p(h) cancels identically in the derivative difference.
    # Compute power-sum polynomials by the finite difference identity.
    from sympy import bernoulli
    from math import comb
    M=target+valuation(u,p)+6
    assert 2*M-2*floorlog(M+1,p)>target+valuation(u,p)
    coeff=[F(0)]*(M+2)
    for k in range(1,M+1):
        c=F((-1)**(k+1)*h**k,k)*sum(F(1,i**k) for i in range(1,h) if i%p)
        for j in range(1,k+2):
            t=k+1-j
            bt=F(-1,2) if t==1 else F(bernoulli(t))
            coeff[j]+=c*comb(k+1,j)*bt/(k+1)
    def H(z):
        v=F(0)
        for a in reversed(coeff):
            v=v*(z/h)+a
        return v
    def log(z):
        return sum((-1)**(i+1)*z**i/i for i in range(1,M+1))
    local=sum(a*(H(-j*x)-H(j*x)) for j,a in w)/u
    correction=sum(a*(log(j*x)-log(-j*x)) for j,a in w)/u
    v1=valuation(local+coeff[1]/h,p)
    v2=valuation(correction-1,p)
    assert min(v1,v2)>=target
    print('local',m,p,s,target,v1,v2,flush=True)


def gram_test(m,primes,X):
    q,w=weights(m)
    n=q//prod(p**valuation(q,p) for p in primes)
    factors=factorint(n)
    assert any(p**(e-1)>2 for p,e in factors.items())
    pairs=[(j,a) for j,a in w if gcd(n,j)==1]
    cols=[v for v in range(1,X+1) if gcd(v,q)==1]
    assert len({v*j for v in cols for j,a in pairs})==len(cols)*len(pairs)
    norm=sum(a*a for j,a in pairs)
    def K(t):
        res=F(1)
        for p,e in factors.items():
            if t%p**e==0:
                continue
            if t%p**(e-1):
                return F(0)
            res*=-F(1,p-1 if e>1 else p-2)
        return res
    def H(u,v):
        return sum(a*b*(K(j*u-k*v)-K(j*u+k*v))
                   for j,a in pairs for k,b in pairs)/norm
    loss=max(sum(abs(H(u,v)-int(u==v)) for v in cols) for u in cols)
    bound=F(4*m*X*4**len(factors),n)
    assert loss<=bound
    print('gram',m,primes,len(cols),float(loss),float(bound),flush=True)


if __name__=='__main__':
    for p in (2,3,5):
        for m in (3,5,7):
            local_test(m,p,3)
    for m in (13,14,18,24):
        gram_test(m,(2,3),80)
        gram_test(m,(3,5),80)
