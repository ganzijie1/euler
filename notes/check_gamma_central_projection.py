from math import comb,gcd,lcm
from flint import fmpq as Q,arb
from sympy import primerange
from check_gamma_central_height import check


def project(a,k,T,x):
    L=2*lcm(*range(1,T+1))
    assert (L*x).denominator==1
    vals=[]
    gs=[0]
    for n in range(a,T-k+1):
        z,y=divmod(L*(2*n+k),2*k*n*comb(n+k,k))
        assert y==0
        vals.append(z)
        gs.append(gcd(z,gs[-1]))
    assert gs[-1]==1
    total=int(L*x)
    coeff=[]
    for i in range(len(vals)-1,0,-1):
        mod=gs[i]//gs[i+1]
        c=(total//gs[i+1]*pow(vals[i]//gs[i+1],-1,mod))%mod
        if 2*c>mod:
            c-=mod
        total-=c*vals[i]
        coeff.append(c)
    assert total%vals[0]==0
    coeff.append(total//vals[0])
    assert sum(v*w for v,w in zip(vals,coeff[::-1]))==int(L*x)
    assert max(map(abs,coeff))<=abs(L*x)/vals[0]+4*T**3
    return max(map(abs,coeff))


def example():
    r,M=24,1024
    S,A,C=check(r,M,[3,5,7,11,13,17,19])
    # Search using A alone. Certify the final error independently.
    best=Q(1)
    for q in primerange(2*r+2,4097):
        j=int((A*q+Q(1,2)).floor())
        e=abs(q*A-j)
        if e<best:
            best=e
            choice=j,q
    j,q=choice
    diff=(Q(j,q)-A)/C
    T=5*M
    height=project(64,2*r+2,T,diff)
    err=abs(q*S*arb.const_euler()-j)
    assert err>0
    print("q",q,"numerator",j,"height",height,"scaled error",float(err))


if __name__=='__main__':
    example()
