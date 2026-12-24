from math import gcd, lgamma, log, fsum, pi, sin, cos
from functools import lru_cache

@lru_cache(None)
def sums(m, v):
    residues = [(2*v*j) % m for j in range(1, m//2+1)]
    assert 0 not in residues
    return (2*m*fsum(lgamma(a/m)-lgamma(1-a/m) for a in residues),
            sum(4*a-2*m for a in residues))

count = 0
for m in range(3, 32, 2):
    for p in [3,5,7,11]:
        if m%p == 0:
            continue
        for v in range(1,m):
            if gcd(m,v)>1:
                continue
            lifts = [sums(m*p,u) for u in range(v,m*p,m) if u%p]
            t,w = sums(m,v)
            a,b = sums(m,p*v%m)
            c,d = sums(m,pow(p,-1,m)*v%m)
            assert sum(row[1] for row in lifts)==p*((p+1)*w-b-d)
            assert abs(fsum(row[0] for row in lifts)-p*((p+1)*t-a-c-(w-b)*log(p)))<1e-8
            count += 1
print('mixed trace cases',count)

def y(d,k):
    return 0.5772156649015329+log(d)-fsum(
        log(2*sin(pi*j/d))/cos(pi*(k*j%d)/d)**2 for j in range(1,d))

def estimate(d,k,m):
    # The polynomial vanishes twice at 3 and once at 9.
    coeff = [1.]
    for root in [3,3,9,1/3,1/9]:
        coeff = [(a-root*b)/(1-root) for a,b in zip([0]+coeff,coeff+[0])]
    return fsum(c*sums(d*n,1+k*n)[0] for i,c in enumerate(coeff)
                for n in [m*3**i])

for d,k in [(1,0),(3,1),(5,2),(9,2),(15,1),(15,4)]:
    a = estimate(d,k,d*(1+2*(6//d)))
    b = estimate(d,k,d*(1+2*(90//d)))
    print(d,k,a-y(d,k),b-y(d,k))
    assert abs(b-y(d,k)) < 0.003

