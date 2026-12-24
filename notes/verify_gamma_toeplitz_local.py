from fractions import Fraction as F
from sympy import bernoulli
from functools import lru_cache

def check(p,h):
    digits=2*h+4
    modulus=p**digits
    def mod(u):
        return u.numerator*pow(u.denominator,-1,modulus)%modulus
    @lru_cache(None)
    def lg(u):
        t=pow(u,p-1,modulus)-1
        return mod(sum((F((-1)**(j-1)*t**j,j) for j in range(1,2*digits+3)),F(0))/(p-1))
    B={j:2*(F(2)**(1-j)-1)*F(bernoulli(j))/(j*(j-1)) for j in range(2,2*digits+4,2)}
    def beta(k):
        q=p**k
        ans=-lg(2)
        for a in range(1,q):
            unit=a
            while unit%p==0:
                unit//=p
            v=2*a*(lg(unit)-lg(2)-1)
            for j in B:
                v+=mod(B[j]*a*F(2*q,a)**j)
            ans+=(-1)**a*v
        return ans%modulus
    a,b,c=[beta(k) for k in range(h,h+3)]
    assert (b-a)%p**(h+1)==p**h
    err=c-(p+1)*b+p*a+(p*p-1)*(p*p-p)*p**(2*h)*lg(2)*pow(3,-1,modulus)
    assert err%modulus==0,(p,h,err%modulus)
    print(p,h,digits,'passed',flush=True)

if __name__=='__main__':
    for p,h in [(5,1),(5,2),(7,1),(7,2),(11,1),(13,1),(17,1)]:
        check(p,h)
