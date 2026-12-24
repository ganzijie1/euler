from math import gcd
from sympy import divisors, mobius, totient
from fractions import Fraction as Q

count=0
for p in [5,7,11,13,17,19,23]:
    for n in range(p,501,p):
        m=n
        while m%p==0:
            m//=p
        coef=[0]*p
        for d in divisors(m):
            v=pow(int(d),-1,p)
            coef[min(v,p-v)]+=int(mobius(d))*(1 if 2*v<p else -1)
        mult=int(totient(n))//(p-1)
        assert max(map(abs,coef))<=mult
        for u in range(1,p):
            a=sum(Q(i,n)-Q(1,2) for i in range(u,n,p) if gcd(i,n)==1)
            b=sum(c*(Q(u*j%p,p)-Q(1,2)) for j,c in enumerate(coef))
            assert a==b
            count+=1
print(count,'projection checks')
