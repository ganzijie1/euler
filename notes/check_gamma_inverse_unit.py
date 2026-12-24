"""Exact valuation checks for the interpolation bases in gamma_inverse_unit."""
from math import isqrt


def vp(x,p):
    n=0
    while x%p==0:
        n+=1
        x//=p
    return n


def worst(nodes,p):
    gain=[2*(len(nodes)-1)*vp(i,p) for i in nodes]
    for b,i in enumerate(nodes):
        for a in range(b):
            t=vp(i*i-nodes[a]**2,p)
            gain[a]-=t
            gain[b]-=t
    return min(gain)


def test(n,p):
    if p==2:
        nodes=[1]
        m=2
        while len(nodes)<n:
            nodes.extend(m*u for u in range(1,m,2))
            m*=2
        assert 2*max(nodes[:n])<=8*n*n
        assert worst(nodes[:n],2)>=0
        return 1
    K=0
    nodes=[]
    while len(nodes)<n:
        for u in range(1,(p**(K+1)+1)//2):
            if u%p:
                nodes.append(u*p**K)
            if len(nodes)==n:
                break
        if len(nodes)<n:
            K+=1
    H=(n-1)//p**K+1
    assert max(nodes)*16*H<=128*n*n
    assert worst(nodes,p)>=0
    if K==0:
        return 1
    others=[]
    u=0
    while len(others)<min(n,H*p):
        u+=1
        if u%p:
            others.append(u)
    for l in range(1,K):
        others.extend(p**l*u for u in range(1,H*p**(l+1)+1) if u%p)
    others=others[:n]
    assert len(others)==n and p*max(others)<=12*n*n
    assert worst(others,p)>=-6*H
    return 2


if __name__=="__main__":
    count=0
    for n in [*range(3,35),41,63,64,65,81,95,128,129]:
        for p in range(2,2*n+10):
            if all(p%j for j in range(2,isqrt(p)+1)):
                count+=test(n,p)
    print(count,"local bases checked")
