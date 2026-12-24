"""Finite lattice membership via Hermite normal form."""
from math import lcm,comb
from sympy import primerange
from flint import fmpz_mat


def index(r,N,M,both=True):
    primes=list(primerange(2,M+r))
    L=lcm(*range(1,r+1))
    p=[sum((-1)**(i-1)*comb(r,i)*(L//i) for i in range(j+1,r+1)) for j in range(r)]
    D=lcm(*range(1,M))
    data=[[1] for n in range(N,M+1)]
    if both:
        h=0
        for n in range(1,M+1):
            if n>=N:
                data[n-N].append(h)
            h+=D//n
    for q in primes:
        val=[0]*(M+r)
        t=q
        while t<M+r:
            for j in range(t,M+r,t):
                val[j]+=1
            t*=q
        for n,row in enumerate(data,N):
            row.append(sum(a*b for a,b in zip(p,val[n:n+r])))
    B=fmpz_mat([row[::-1] for row in data]).hnf()
    active=[row for row in B.tolist() if any(row)]
    if not active or any(active[-1][:-1]):
        return 0
    if not both:
        return int(active[-1][-1])
    if len(active)<2 or any(active[-2][:-2]):
        return 0
    return int(active[-1][-1]),int(active[-2][-2]),D%int(active[-2][-2])==0


if __name__=='__main__':
    for r in range(3,16):
        p=max(primerange(2,r+1))
        first=p*p-r+1
        for M in range(first,first+50):
            value=index(r,3,M)
            if value and value[0]==1 and value[-1]:
                print(r,first,M,index(r,3,first-1,False),flush=True)
                break

