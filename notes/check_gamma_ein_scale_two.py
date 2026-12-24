from fractions import Fraction as Q
from math import gcd

primes=[i for i in range(2,301) if all(i%j for j in range(2,i))]
assert 1-sum(Q(1,p*p) for p in primes)-Q(1,300)>Q(26**2,2*25**2)
bad=[]
near=[]
for m in range(3,25):
    period=[sum(gcd(i,j)==1 for j in range(1,i+1)) for i in range(1,m+1)]
    slope=sum(Q(y,i+1) for i,y in enumerate(period))-Q(m+1,2)
    assert slope>0
    stop=3000
    assert slope*stop>=m*(m+1)//2+Q(m+1,2)
    count=0
    for n in range(1,stop+1):
        count+=sum(gcd(i,n)==1 for i in range(1,m+1))
        if n>=m and count<((m+1)*(n+1)-1)//2:
            bad.append((m,n,count))
        if n>=m and count<(m+1)*(n+1)//2:
            near.append((m,n,count))
print(near)
assert all((m+1)*(n+1)//2<=24 for m,n,_ in near)
print(bad)
assert bad==[(4,4,11),(4,6,16),(6,6,23)]
assert pow(5,23,47)!=1
for d,p in [(4,7),(12,23)]:
    f=lambda x:(pow(x,d-1,p)-1)%p
    assert f(0)!=0
    for a in range(1,2*d+1):
        for b in range(1,2*d//a+1):
            assert (f(a*b)-f(a)-f(b))%p==0
    print(d,p,'first failure',next(n for n in range(2*d+1,100) if any(n%a==0 and (f(n)-f(a)-f(n//a))%p for a in range(2,n))))
