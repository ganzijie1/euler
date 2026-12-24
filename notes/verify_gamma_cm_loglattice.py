from math import gcd
from random import Random
from sympy import primerange

def bezout(a,b):
    if not b:
        return (1 if a>=0 else -1),0
    x,y=bezout(b,a%b)
    return y,x-(a//b)*y

def check(N,m,rng):
    n=[rng.randrange(-1000,1001) for i in range(N+1)]
    target=rng.randrange(-100000,100000)
    total=rng.randrange(-10000,10000)
    primes=list(primerange(2,N+1))
    def err(p):
        h=p
        e=0
        while h<=N:
            e+=sum((i-m)*n[i] for i in range(h,N+1,h))
            h*=p
        return e
    for p in primes[1:]+[2]:
        if 2*p>N:
            n[p]=0
            continue
        a,b=p-m,(2*p-m)*(2 if p==2 else 1)
        u,v=bezout(a,b)
        e=err(p)
        g=gcd(a,b)
        if e%g:
            assert p==2 and m%4==2 and e%4==2
            n[8]+=1
            e=err(p)
        assert e%g==0 and u*a+v*b==g
        n[p]-=u*(e//g)
        n[2*p]-=v*(e//g)
    def slope():
        return sum((i-1)*n[i] for i in range(1,N+1))
    delta=target-slope()
    for j,t in [(3,2*(9-m)),(9,m-3),(2,-10*(4-m)),(4,-5*(m-2)),(m,1)]:
        n[j]+=t*delta
    n[1]+=total-sum(n[1:])
    assert sum(n[1:])==total and slope()==target and all(err(p)==0 for p in primes)
if __name__=='__main__':
    rng=Random(20261219)
    count=0
    for N in [32,64,128,256,512]:
        for m in range(3,N//2):
            check(N,m,rng)
            count+=1
    print(count,'integer corrections passed')
