from math import prod,comb
from random import Random
from verify_gamma_harmonicflat import solve


def check(data,B,seed):
    rng=Random(seed)
    s=max(v*q**u for q,u,v in data)
    D=prod(q**min(u,v) for q,u,v in data)
    rows=[]
    for q,u,v in data:
        n=q**u
        mod=q**v
        A=[rng.randrange(mod) for _ in range(n)]
        A[0]+=B-sum(A)
        c=[sum(a*comb(i,l) for i,a in enumerate(A)) for l in range(s+1)]
        rows.append((n,mod,q**min(u,v),A,c))
    P=[B]
    for i in range(1,s+1):
        t=sum(c[i]*(D//m)*pow(D//m,-1,m) for n,M,m,A,c in rows)%D
        z=rng.randrange(-10**30,10**30)
        t+=D*((z-t+D//2)//D)
        assert abs(z-t)*2<=D
        P.append(t)
        for n,M,m,A,c in rows:
            a,b=solve([n,M],t-c[i])
            c[i]+=b*M
            for h in range(1,min(n,s-i+1)+1):
                c[i+h-1]+=a*comb(n,h)
            assert c[i]==t
    for n,M,m,A,c in rows:
        targets=A.copy()
        for i,y in enumerate(P):
            for j in range(i+1):
                targets[j%n]-=y*(-1)**(i-j)*comb(i,j)
        assert not any(t%M for t in targets)


if __name__=='__main__':
    for data in [[(2,1,6),(3,2,1),(5,2,3)],[(2,4,1),(7,1,3),(11,1,1)],[(2,3,3),(3,2,2),(5,1,1)]]:
        for seed in range(30):
            check(data,seed-15,seed)
        print(data,'passed')
