"""Exact integer-grid construction. The weights b_j may be chosen deterministically for testing."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb,lcm
from sympy import primerange


def grid(d,k):
    m=d//2
    J=lcm(*range(1,k+1))
    M=lcm(*range(1,d+1))
    f={j:(-1)**(j-1)*M*comb(d,m-j)//(j*comb(d,m)) for j in range(1,m+1)}
    f.update({-j:-a for j,a in f.items()})
    H=[1]
    count=0
    for j in range(1,k):
        total=round(F((d+1)*(comb(k,2)-comb(k-j,2)),comb(k,2)))
        for _ in range(total-count):
            H=[a-b for a,b in zip(H+[0]*j,[0]*j+H)]
        count=total
    assert count==d+1
    out=defaultdict(int)
    c0=1
    for p in primerange(d+1):
        P=p
        while P*p<=d:
            P*=p
        cp=pow(M//P,-1,P)
        c0-=cp*(M//P)
        n=m*J*P
        # Coefficients of P times the numerator, shifted by n
        buf=[0]*(2*n+1)
        for j,a in f.items():
            buf[n+j*J]+=P*cp*a
            buf[n+j*J*P]-=cp*a
            out[F(j,P)]+=cp*a
        for i in range(len(buf)-len(H)+1):
            v=buf[i]
            if not v:
                continue
            t=round(F(v,P))
            for r,a in enumerate(H):
                buf[i+r]-=v*a
                if t and a:
                    out[F(i+r-n,J*P)]-=t*a
        assert not any(buf)
    assert c0%M==0
    for j,a in f.items():
        out[F(j)]+=c0//M*a
    out={x:v for x,v in out.items() if v}
    assert all(abs(x)<=m and x.denominator<=J*d for x in out)
    for a in range(d+1):
        assert sum(v*x**a for x,v in out.items())==int(a==1)
    print(d,k,J,len(out),max(x.denominator for x in out),sum(map(abs,out.values())),M,flush=True)
    return out


if __name__=='__main__':
    for d,k in [(4,3),(6,3),(8,4),(10,4),(14,4),(18,4),(24,4),(32,4)]:
        grid(d,k)
