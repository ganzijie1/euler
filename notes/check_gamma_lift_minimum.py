from math import gcd,comb
from sympy import prevprime,primerange

def solve(k,A,r):
    b=[a**k-1 for a in range(A+1)]
    d=[0]*(A+1)
    g=[0,0,b[2]]
    for a in range(3,A+1):
        g.append(gcd(g[-1],b[a]))
    assert g[-1]==1
    for a in range(A,2,-1):
        mod=g[a-1]//g[a]
        d[a]=r//g[a]*pow(b[a]//g[a],-1,mod)%mod
        r-=d[a]*b[a]
    assert r%b[2]==0
    sign=1 if r>=0 else -1
    r=abs(r)//b[2]
    for a in range(A,2,-1):
        t,r=divmod(r,b[a])
        d[a]+=sign*b[2]*t
    d[2]=sign*r
    return d

def check(M):
    p=int(prevprime(M+1))
    T=p*p
    A=T//M
    Q=[0]*(T+1)
    w=[(-1)**(i+1)*comb(p,i) for i in range(p+1)]
    for i in range(1,p+1):
        Q[i]+=2*w[i]
        for j in range(1,p+1):
            Q[i*j]-=w[i]*w[j]
    for k in range(p,M):
        r=-sum(z*comb(i,k) for i,z in enumerate(Q) if z)
        d=solve(k,A,r)
        for a in range(2,A+1):
            if d[a]:
                for i in range(k+1):
                    c=d[a]*(-1)**(k-i)*comb(k,i)
                    Q[a*(i+1)]+=c
                    Q[i+1]-=c
    assert Q[0]==0 and sum(Q)==1 and Q[T]%p==p-1
    for l in primerange(2,T+1):
        v=0
        t=l
        while t<=T:
            v+=sum(Q[t::t])
            t*=l
        assert not v
    for i in range(1,M):
        assert not sum(z*t**i for t,z in enumerate(Q) if z)
    print(M,p,T,sum(map(abs,Q)).bit_length())

if __name__=='__main__':
    for M in [11,12,16,20,28,34,40,52,58,70,88,96,112,126]:
        check(M)
