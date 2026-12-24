from math import log
from sympy import primerange
from flint import nmod_mat


def check(n,scale):
    r=int(scale*n/log(n))
    prime=1000000007
    inv=[0]+[pow(i,-1,prime) for i in range(1,n+r+1)]
    H=[0]
    for value in inv[1:]:
        H.append((H[-1]+value)%prime)
    primes=list(primerange(2,2*(n+r)+1))
    columns=[p for p in primes if n+r<p<=2*n or 2*(n+r)<3*p<=3*n]
    ids=[p if p>n else 2*p for p in columns]
    assert len(set(ids))==len(ids)
    mat=[]
    full=[]
    for m in range(n,n+r):
        w=[0]*(2*m+1)
        c=1
        for i in range(m):
            w[m+i+1]=(w[m+i]+2*c*c*(H[m-i]-H[i]))%prime
            c=c*(m-i)*inv[i+1]%prime
        assert w[m+1:]==w[m+1:][::-1]
        row=[]
        for p in primes:
            a=p
            value=0
            while a<=2*m:
                value+=sum(w[a::a])
                a*=p
            row.append(value%prime)
        full.append(row)
        projected=[w[j] for j in ids]
        assert projected==[value for p,value in zip(primes,row) if n+r<p<=2*n or 2*(n+r)<3*p<=3*n]
        mat.append(projected)
    a=nmod_mat(mat,prime).rank()
    b=nmod_mat(full,prime).rank()
    if len(ids)>4*r-2:
        assert a==r
    print(n,r,len(ids),a,len(primes),b,flush=True)


if __name__=='__main__':
    for n in (100,250,500,1000,2000):
        for scale in (0.30,1.0,1.7,2.5):
            check(n,scale)
