from fractions import Fraction as Q
from math import factorial,prod

N = 110
primes = [p for p in range(3,N+1,2) if all(p%j for j in range(2,p))]
def v(x,p):
    assert x
    s = 0
    while x%p==0:
        s += 1
        x //= p
    return s

def mod(x,p):
    return x.numerator*pow(x.denominator,-1,p)%p

def extend(a,n):
    den = 2**(n-1-v(n,2))*prod(p**(v(factorial(n),p)+(n-1)//p) for p in primes if p<=n)
    x,D = 1,2
    for p in primes:
        if p>n:
            break
        q,d=divmod(n,p)
        if d:
            u=mod(Q(factorial(p*q)*p**q,den),p)
            r=mod(d**q*a[d],p)*pow(u,-1,p)%p
            x+=D*((r-x)*pow(D,-1,p)%p)
            D*=p
    return Q(x+D,den)

a = [Q(0),Q(1)]
e = [Q(1)]
f = [Q(0),Q(0)]
for n in range(2,N+1):
    a.append(extend(a,n))
    e.append(sum(i*a[i]*e[n-1-i] for i in range(1,n))/(n-1))
    f.append(n*a[n]-sum(a[i]*e[n-i] for i in range(1,n+1)))
count=forced=0
for p in primes:
    for n in range(p,N+1):
        q,d=divmod(n,p)
        for w in a,f:
            assert not mod(factorial(q*p)*p**q*w[n]-d**q*w[d],p)
            count+=1
        if d and mod(f[d],p):
            assert v(f[n].denominator,p)==v(factorial(q*p),p)+q
            forced+=1
print('f2',f[2],'identities',count,'forced',forced)
