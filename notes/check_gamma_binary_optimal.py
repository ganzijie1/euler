"""Construct exact nearest-grid corrections and verify the integer projections."""
from fractions import Fraction as F
from math import lcm,gcd,comb


def test(N,K,seed):
    J = N//2
    E = lcm(*range(1,2*K))
    D = lcm(*range(1,2*N))
    R = F(seed,D)
    delta = F(round(R*E),E)-R
    ds = [2*j*(2*j+1) for j in range(J,N)]
    prefix = [1]
    for d in ds:
        prefix.append(lcm(prefix[-1],d))
    assert prefix[-1]==D
    a = [0]*len(ds)
    rest = delta
    for i in reversed(range(len(ds))):
        q = prefix[i+1]//prefix[i]
        num = rest*prefix[i+1]
        assert num.denominator==1
        a[i] = int(num)*pow(prefix[i+1]//ds[i],-1,q)%q
        if 2*a[i]>q:
            a[i] -= q
        rest -= F(a[i],ds[i])
    assert rest.denominator==1 and abs(rest)<=len(ds)
    for i in range(abs(int(rest))):
        a[i] += ds[i]*(1 if rest>0 else -1)
    b = [0]*(2*N+1)
    for j,v in enumerate(a,J):
        b[2*j] += v
        b[j] -= v
        b[2*j+2] -= v
        b[j+1] += v
    assert sum(b)==0 and max(map(abs,b))<=24*N*N
    H = A = F(0)
    logs = {}
    for n in range(1,len(b)):
        A += H*b[n]
        H += F(1,n)
        m = n
        for q in range(2,n+1):
            while m%q==0:
                logs[q] = logs.get(q,0)+b[n]
                m //= q
    assert not any(logs.values()) and A==delta
    assert abs(delta)*D<=(D//E)//2
    return max(map(abs,b))


if __name__=='__main__':
    cases = [test(N,K,v) for N in range(3,61) for K in range(2,N)
             for v in (1, -7*N**6, lcm(*range(1,2*N))//(2*lcm(*range(1,2*K))))]
    print(len(cases), max(cases))
