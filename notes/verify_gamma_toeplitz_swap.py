from fractions import Fraction as F
from sympy import bernoulli

def verify(p,k):
    Q=p**k
    prec=2*k+4
    modulus=p**prec
    def mod(x):
        return x.numerator*pow(x.denominator,-1,modulus)%modulus
    def log(a):
        u=pow(a,p-1,modulus)-1
        return mod(sum((F((-1)**(j-1)*u**j,j) for j in range(1,2*prec+4)),F())/(p-1))
    B={m:F(bernoulli(m)) for m in range(2,2*prec+4,2)}
    ans=0
    for j in range(1,Q):
        if not j%p:
            continue
        # Expansion at j/(2Q), hence B_1=-1/2.
        ans+=(2*j-2*Q)*(log(j)-log(2))-2*j
        for m,b in B.items():
            ans+=mod(F(2*j,m*(m-1))*b*F(2*Q,j)**m)
    assert ans%(Q*Q)==0
    limit=0
    for j in range(1,p):
        limit-=log(j)+mod(F(-p,2*j))
        for m,b in B.items():
            limit+=mod(F(p,j)**m*b/m)
    observed=ans//(Q*Q)*p*pow(p-1,-1,modulus)-log(2)
    target=limit*pow(p-1,-1,modulus)
    assert (observed-target)%(p**4)==0,(p,k,observed%p**4,target%p**4)
    print(p,k,target%p**4)

if __name__=='__main__':
    for p in (5,7,11,13,17):
        for k in (2,3):
            verify(p,k)
