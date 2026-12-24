"""Check the triangular correction over every prime in the specified range."""
from math import comb, prod, log, floor
from sympy import primerange
from fractions import Fraction as Q

def run(N,h):
    B=h*log(N/h)
    X=N//4+20*h
    primes=list(primerange(floor(100*B)+1,N//2+1))
    assert primes[0]**2>N
    buckets={}
    n=max(1,floor(B/log(N)))
    for i,(r,p) in enumerate(sorted((((X+p-1)//p)*p,p) for p in primes)):
        buckets.setdefault((i//n,floor(r/B)),[]).append((r,p))
    previous=set()
    for group in reversed(list(buckets.values())):
        l,r=group[0][0],group[-1][0]
        a,b=l//2-3*h,r//2+1
        z=[(a,1)]
        for j in range(2*h+1):
            z.append((b+j,-(-1)**j*comb(b+j-a-1,j)*comb(b+2*h-a,2*h-j)))
        u=[(t,c*comb(2*t+2*h-1,2*h)) for t,c in z]
        assert sum(c for _,c in u)==0
        assert all(sum(c*(Q(1,2*t+i)-Q(1,t+i)) for t,c in u)==0 for i in range(h))
        end=2*(b+2*h)
        protect=prod(range(2*a,l))*prod(range(r+1,end+1))*prod(range(N//2+1,2*X+10*h+1))
        for _,p in group:
            while protect%p==0:
                protect//=p
        def value(p):
            def H(n):
                return sum(pow(i,-1,p) for i in range(1,n//p+1))
            return protect*sum(c*(H(2*t-1)-H(t-1)) for t,c in u)%p
        assert all(value(p) for _,p in group)
        # Check every earlier prime whose multiple enters the current interval.
        for p in previous:
            if ((2*a+p-1)//p)*p<=end:
                assert not value(p)
        previous.update(p for _,p in group)
    print(N,h,len(primes),len(buckets),max(map(len,buckets.values())))

if __name__=="__main__":
    for N,h in [(16384,4),(32768,7),(65536,11)]:
        run(N,h)
