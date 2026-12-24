from fractions import Fraction as F
from math import lcm, gcd, factorial, comb
a=[F(0),F(1)]
e=[F(1)]
for i in range(1,171):
    e.append(sum(j*a[j]*e[i-j] for j in range(1,i+1))/i)
    a.append(sum(a[j]*e[i+1-j] for j in range(1,i+1))/i)
c=[i*x for i,x in enumerate(a)]
D=[lcm(*(t.denominator for t in c[:j+1])) for j in range(len(c))]
count=0
for k in [3,5,7,11,13,17,19,23,29,31]:
    M=10**k*factorial(k-2)
    J=[sum((-1)**(1+i)*comb(j,i)*(M//j) for j in range(max(i,1),k-1)) for i in range(k)]+[1]
    h=[sum(x*y for x,y in zip(J,c[j:])) for j in range(4*k+6)]
    for n in range(4*k,4*k+6):
        if n%k==1:
            continue
        x=[int(v*D[n]) for v in c[:n+1]]
        y=[int(v*D[n+k]) for v in h[:n+1]]
        assert all(F(b,D[n+k])==a0 for a0,b in zip(h,y))
        idx=0
        for i in reversed(range(n+1)):
            for j in range(i):
                idx=gcd(idx,x[i]*y[j]-x[j]*y[i])
            if idx==1:
                break
        assert idx==1,(k,n,idx)
        count+=1
print('full index',count)
