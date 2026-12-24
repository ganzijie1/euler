import mpmath as m
from math import gcd
m.mp.dps=42
count=0
for p,H in [(3,5),(5,3),(7,3),(11,2)]:
    prev={0:m.euler}
    for h in range(1,H+1):
        n=p**h
        f=[0]+[m.sec(m.pi*j/n)**2 for j in range(1,n)]
        g=[0]+[m.log(2*m.sin(m.pi*j/n)) for j in range(1,n)]
        z={u:m.euler-sum(f[u*j%n]*g[j] for j in range(1,n)) for u in range(n) if gcd(u,n)==1}
        c=(p+1)*(n-1)//(p-1)
        assert abs(sum(z.values())/len(z)-m.euler+c*m.log(p))<m.mpf('1e-32')
        if h>=2:
            for a in prev:
                diff=sum(z[a+j*n//p] for j in range(p))/p-(p+1)*prev[a]+p*older[a%(n//(p*p))]
                assert abs(diff)<m.mpf('1e-32')
                count+=1
        older,prev=prev,z
print('conditional means',count)
