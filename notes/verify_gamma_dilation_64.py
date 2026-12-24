"""Reconstruct the two rational witnesses and test them without using gamma."""
from check_gamma_dilation_quotient import quotient
from flint import fmpq as Q
from math import comb

r,N,M=64,24,96
u,v,_,_,lift=quotient(r,N,M)
assert abs(u[0]*v[1]-u[1]*v[0])==1
for S,A in (u,v):
    w=[lift[j,0]*S+lift[j,1]*A for j in range(M-N+1)]
    assert sum(w)==S
    assert sum(a*sum(Q(1,i) for i in range(1,n)) for n,a in enumerate(w,N))==A
    coeff=[Q(0)]*(M+r)
    for n,a in enumerate(w,N):
        for i in range(1,r+1):
            coeff[n+i-1]+=a*sum(Q((-1)**(j-1)*comb(r,j),j) for j in range(i,r+1))
    for k in range(M+r-1,1,-1):
        divisor=next((p for p in range(2,k) if k%p==0),None)
        if divisor:
            coeff[divisor]+=coeff[k]
            coeff[k//divisor]+=coeff[k]
        else:
            assert coeff[k]==0
    def beta(a,b):
        return Q(1,a*comb(a+b-1,a))
    norm=sum(a*b*beta(N+i+j,r) for i,a in enumerate(w) for j,b in enumerate(w))
    error2=norm*beta(N-2,r)/(r+1)**2
    assert error2<Q(9,10**46)
    print(S,A,float(error2)**0.5)

