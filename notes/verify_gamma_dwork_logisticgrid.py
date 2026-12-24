from math import lcm,comb
from fractions import Fraction as Q
import mpmath as mp
import sympy as s
def moment(k):
    return Q((-1)**k*s.bernoulli(2*k,s.Rational(1,2)))
def build(n,M=64):
    J=n*n*M
    D=2**(60*n)*lcm(*range(1,2*n+2))
    mu=[moment(k)*M**k for k in range(n+1)]
    S=2**(n+1)
    target=[v*D-S*sum(j**k for j in range(J+1)) for k,v in enumerate(mu)]
    import numpy as np
    from scipy.optimize import linprog
    scale=float(1/D)
    A=np.array([[float(j**k/v) for j in range(J+1)] for k,v in enumerate(mu)])
    opt=linprog(np.arange(J+1)**0.5,A_eq=A,b_eq=[float(u/v/D) for u,v in zip(target,mu)],bounds=(0,None))
    assert opt.success
    ids=list(np.flatnonzero(opt.x>0).astype(int).tolist())
    assert len(ids)==n+1
    W=[Q(S)]*(J+1)
    for j,z in zip(ids,s.Matrix([[j**k for j in ids] for k in range(n+1)]).inv()*s.Matrix(target)):
        assert z>0
        W[j]+=Q(z)
    for i in range(J-n):
        t=W[i]-round(W[i])
        for k in range(n+2):
            W[i+k]-=t*(-1)**k*comb(n+1,k)
    assert min(W)>0 and all(v.denominator==1 for v in W)
    for k in range(n+1):
        assert sum(v*j**k for j,v in enumerate(W))==mu[k]*D
    return D,list(map(int,W))
def check(n,p,D,W,M=64):
    mp.mp.dps=60
    H=lambda k: mp.harmonic(k)
    lb=sum(sum(w*mp.log((p*n+r-p/2)**2+p*p*j/M) for j,w in enumerate(W)) for r in range(1,p))/(2*D)
    err=abs(p*H(p*n)-H(n)-lb-(p-1)*mp.euler-mp.log(p))
    assert err<=(p-1)*float(moment(n))/n/(n-.5)**(2*n)
    P=p**(2*n+6)
    for j in range(n+1,2*n+4):
        v=sum(w*i**j for i,w in enumerate(W))
        q=(moment(j)-Q(v,D*M**j))*p**(2*j)/j
        assert q.numerator%p**(2*n-1)==0 and q.denominator%p
    return mp.nstr(err,4)
if __name__=='__main__':
    for n in range(2,8):
        D,W=build(n)
        print(n,len(W),[check(n,p,D,W) for p in (5,7,11)])
