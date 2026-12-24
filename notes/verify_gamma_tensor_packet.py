"""Exact local checks for several weighted harmonic sums."""
from math import comb, prod
from fractions import Fraction as Q


def check(d,s,p,K,m):
    P=p**K
    x0=(P+m-1)//m
    k=d+s+1
    assert x0>max(2*k,(4*s+6)*m) and m%p
    indexes=[t for t in range(2*s+2) if (x0+t)%p][:s+1]
    det=prod(m*(j-i) for i in indexes for j in indexes if j>i)
    r=1
    while det%p==0:
        det//=p
        r+=1
    mod=p**r
    first=(x0-k)*(m-s-1)
    last=(x0+2*s+1)*m
    H={}
    total=0
    for n in range(first,last+1):
        term=Q(P,n)
        total=(total+int(term.numerator)*pow(int(term.denominator),-1,mod))%mod
        if n==P:
            continue
        half=Q(P,2*n)
        H[n]=(total-int(half.numerator)*pow(int(half.denominator),-1,mod))%mod
    rows=[]
    for t in range(2*s+2):
        w={}
        for a in range(k+1):
            i=x0+t-a
            for b in range(s+2):
                n=i*(m-b)
                w[n]=w.get(n,0)+i**d*(-1)**(a+b)*comb(k,a)*comb(s+1,b)
        for h in range(-d,s+1):
            assert sum(z*Q(n)**h for n,z in w.items())==0
        rows.append([sum(z*n**h*H[n] for n,z in w.items())%mod for h in range(s+1)])
    for t in indexes:
        for h in range(s+1):
            v=sum(comb(k+j-1,j)*rows[t-j][h] for j in range(t+1))
            assert (v-(x0+t)**d*((x0+t)*m)**h)%mod==0
    print(d,s,p,K,m,mod,'passed',flush=True)


if __name__=='__main__':
    for case in ((4,1,2,15,11),(6,2,2,18,19),(6,2,3,10,14),
                 (8,3,5,7,19),(10,3,43,3,18),(10,4,673,2,121)):
        check(*case)
