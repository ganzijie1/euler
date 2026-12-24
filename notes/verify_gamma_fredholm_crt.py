from math import comb, lcm
from fractions import Fraction as Q
from sympy import primerange
from sympy.ntheory.modular import crt
from mpmath import mp


def order(n,p):
    t=0
    while n%p==0:
        t+=1
        n//=p
    return t

def logp(n,p,N):
    n//=p**order(n,p)
    return (pow(n,(p-1)*N,N*N)-1)//N*pow(p-1,-1,N)%N

count=0
for m in range(3,55):
    D=lcm(*range(1,2*m+1))
    C=comb(2*m,m)
    assert D%C==0
    w=[Q((-1)**(j-1)*comb(2*m,m-j),C*j) for j in range(1,m+1)]
    params=[]
    for p in primerange(5,2*m+1):
        e=order(D,p)
        f=order(C,p)
        M=p**(e+f)
        N=M*p**e
        def ct(q):
            # Only needs modulo N, since R for the base has order >=2e,
            # evaluate the base mod M and the other two terms mod N.
            return (C*(1+logp(q,p,N))-2*sum(
                int(c*j*C)*logp(j,p,N) for j,c in enumerate(w,1)))%N
        target=p*p+7*p+11
        v=(ct((1+D)*D**3)-ct(D**3))%N
        # Evaluate the unit separately to avoid the loss from C.
        delta=(logp((1+D)*D**3,p,N)-logp(D**3,p,N))%N
        assert (v-C*delta)%N==0
        unit=delta//p**e*pow(D//p**e,-1,M)%M
        assert (unit-1)%p**e==0
        params.append((M,(C*target-ct(D**2))*pow(unit,-1,M)%M,
                       unit,ct(D**2)-C*target))
    n=int(crt([x[0] for x in params],[x[1] for x in params])[0])
    assert 0<=n<D*C
    for M,res,unit,base in params:
        assert (base+n*unit)%M==0
        count+=1
    factors=[(D**2, Q(1)), ((1+D)*D**3,Q(n,D*C)),(D**3,-Q(n,D*C))]
    assert all((q*r*c).denominator==1 for q,r in factors for c in w)
    if m<=10:
        mp.dps=500
        z=mp.fsum(int(q*r*c)*(mp.loggamma(1-mp.mpf(j)/q)-mp.loggamma(1+mp.mpf(j)/q))
                  for q,r in factors for j,c in enumerate(w,1))
        assert (z-mp.euler)*(-1)**(m-1)>0
print(count,'simultaneous congruences')
