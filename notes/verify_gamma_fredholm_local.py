from math import factorial
from fractions import Fraction as Q
from sympy import bernoulli

def valuation(a, p):
    if a == 0:
        return 999
    k = 0
    while a % p == 0:
        a //= p
        k += 1
    return k

def evaluate(p,h,digits):
    q=p**h
    mod=p**digits
    m=(q-1)//2
    def unit(x):
        return x//p**valuation(x,p)
    def frac(x):
        return x.numerator*pow(x.denominator,-1,mod)%mod
    # Compute log via the limit (x^(p^n(p-1))-1)/(p^n(p-1)).
    def logunit(x):
        r=mod*(p-1)
        return (pow(x,r,mod*mod)-1)//mod*pow(p-1,-1,mod)%mod
    terms=[frac(Q(bernoulli(2*k))*p**(2*k)/(2*k*(2*k-1))) for k in range(1,digits+1)]
    A=1
    total=1
    moment=0
    for j in range(1,m+1):
        assert valuation(m-j+1,p)==valuation(m+j,p)
        A=-A*unit(m-j+1)*pow(unit(m+j),-1,mod)%mod
        x=unit(j)
        y=pow((q//(j//x)//p)*pow(x,-1,mod),2,mod)
        R=0
        for c in reversed(terms):
            R=(R+c)*y%mod
        v=2*A*(logunit(x)+R)
        total=(total+v)%mod
        moment=(moment+j*j*v)%mod
    assert (24*moment+p**(2*h-1))%p**(2*h)==0
    return total

for p,last in [(5,6),(7,5),(11,4),(13,3),(17,3),(19,3),(23,3)]:
    digits=18
    v=[evaluate(p,h,digits) for h in range(1,last+1)]
    W=(factorial(p-1)+1)//p
    H=sum(pow(j,-1,p) for j in range(1,(p+1)//2))
    assert (v[0]-1+p*W-p*H)%p**2==0
    orders=[min(digits,valuation(b-a,p)) for a,b in zip(v,v[1:])]
    assert all(t>=h+2 for h,t in enumerate(orders,2))
    H2=sum(pow(j,-2,p*p) for j in range(1,(p+1)//2))
    L=-2*sum(j*j*((pow(j,p-1,p*p)-1)//p) for j in range(1,(p+1)//2))
    assert (24*L+1)%p==0
    lead=H2//p*L%p
    for h,(a,b) in enumerate(zip(v,v[1:]),2):
        if (p,h)!=(5,2):
            assert (b-a-lead*p**(3*h-1))%p**(3*h)==0
    print(p,orders,lead)
