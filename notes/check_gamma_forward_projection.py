from math import comb,gcd,lcm,log
from flint import arb
from check_gamma_forward_unit import check,E,Q,P,u


def correction(K,a,T,amount):
    L=lcm(*range(1,T+1))
    assert (amount*L).denominator==1
    vals=[]
    gs=[0]
    for i in range(a,T+2-K):
        z,r=divmod(L,K*comb(i+K-1,K))
        assert r==0
        vals.append(z)
        gs.append(gcd(gs[-1],z))
    assert gs[-1]==1
    x=int(L*amount)
    coeff=[]
    for i in range(len(vals)-1,0,-1):
        mod=gs[i]//gs[i+1]
        c=(x//gs[i+1]*pow(vals[i]//gs[i+1],-1,mod))%mod
        if 2*c>mod:
            c-=mod
        x-=c*vals[i]
        coeff.append(c)
    coeff.append(x//vals[0])
    assert max(map(abs,coeff))<=abs(amount)*K*comb(a+K-1,K)+2*T**2
    return P(coeff[::-1]).left_shift(a)


def project(k):
    A,B,X,G=check(k)
    K=2*k
    T=max(B.degree(),8*K*K)
    a=K*K
    L=lcm(*range(1,T+1))
    q=lcm(*range(1,int(K*log(K))+1))
    j=int((q*A+Q(1,2)).floor())
    target=Q(j,q)
    assert (L*target).denominator==1
    Z=correction(K,a,T,A-target)
    C=B+Z*u**K
    H,S=Q(0),Q(0)
    for i in range(1,C.degree()+1):
        S+=C[i]*H
        H+=Q(1,i)
    assert S==target and C(1)==1
    val=abs(q*arb.const_euler()-j)
    print("multiplier",q,"numerator",j,"scaled error",float(val),"height bits",max(abs(int(v)) for v in Z.coeffs()).bit_length())


if __name__=='__main__':
    for k in (3,4,5,6,8,10):
        project(k)
