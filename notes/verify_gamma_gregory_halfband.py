from verify_gamma_gregory_bandlift import Q, red, build, prod, primerange
from math import log
from collections import Counter
from sympy import factorint


def check(p):
    inv=[Q(1)]
    for j in range(1,p):
        inv.append(-sum(inv[j-i]/(i+1) for i in range(1,j+1)))
    A=[Q(0)]
    for m in range(1,p):
        A.append(-sum(inv[i]/i for i in range(1,p)))
        inv=[inv[0]]+[inv[i]-inv[i-1] for i in range(1,p)]
    primes=list(primerange((p+3)//2,p))
    P=prod(primes)
    D=prod(r for r in primes if abs(3*r-2*p)<=10)
    P*=D
    v=Counter()
    for m,t in build(p).items():
        v[m]=v[p-m]=2*t*p*P
    S=sum(A[m]*t for m,t in v.items())
    def key(r):
        return abs(3*r-2*p)*(59 if 3*r<2*p else 74)
    lower=upper=0
    for r in sorted(primes,key=key):
        if abs(3*r-2*p)<=10:
            continue
        W=Counter()
        if 3*r<2*p:
            y=1+2*((2*p-3*r)//10)
            while 3*(r+y)//2>=p:
                y-=2
            assert y>0
            x,z=(r+y)//2,(r+3*y)//2
            a=p//3
            for i,c in [(2*x,1),(y,-1),(3*x,-1),(z,1),(2*z,-1),(3*y,1),
                        (2*a+2,r),(a+1,-r),(2*a,-r),(a, r)]:
                W[i]+=c
            lower+=1
        else:
            start=max(1,key(r)//300)
            values={}
            for i in range(start,(p-start)//3+1):
                values[red(r*(A[3*i]-2*A[2*i]+A[i]),r)]=i
                if len(values)==2:
                    break
            for i,sign in zip(values.values(),(1,-1)):
                W[i]+=sign
                W[2*i]-=2*sign
                W[3*i]+=sign
            upper+=1
        assert sum(W.values())==sum(i*t for i,t in W.items())==0
        delta=sum(A[i]*t for i,t in W.items())
        unit=red(r*delta,r)
        if 3*r<2*p:
            assert unit==r-1
        c=-red(r*S,r)*pow(D*unit,-1,r)%r
        S+=c*D*delta
        for i,t in W.items():
            v[i]+=c*D*t
        D*=r
    fac=Counter()
    for i,t in v.items():
        for f,b in factorint(i).items():
            fac[f]+=b*t
    assert not any(fac.values())
    assert sum(v.values())==8*p*P
    assert sum(i*t for i,t in v.items())==4*p*p*P
    assert S==sum(A[i]*t for i,t in v.items())
    assert red(S,p)==-8*P%p
    assert all(S.q%r for r in primes)
    print(p,lower,upper,len(str(S.q)),flush=True)


if __name__=='__main__':
    for t in [0.59e-5,0.74e-5,0.59/6,0.74/3]:
        cost=min(max(t/.59,1e-5),1/6)+min(max(t/.74,1e-5),1/3)
        print(t,-t*log(t)-(1-t)*log(1-t)-cost,flush=True)
    for p in [107,139,163,179,211,227,251,283,307]:
        check(p)
