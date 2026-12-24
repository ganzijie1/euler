from fractions import Fraction as F
from math import lcm, gcd
from random import Random
rng=Random(20261219)
a=[F(0),F(1)]
e=[F(1)]
for i in range(1,86):
    e.append(sum(j*a[j]*e[i-j] for j in range(1,i+1))/i)
    a.append(sum(a[j]*e[i+1-j] for j in range(1,i+1))/i)
c=[i*x for i,x in enumerate(a)]
D=[lcm(*(t.denominator for t in c[:j+1])) for j in range(len(c))]
def test(w,n):
    vals=[sum(x*y for x,y in zip(w,c[j:])) for j in range(n+3-len(w))]
    cols=[(D[n]*x,D[n+1]*y) for x,y in zip(vals,vals[1:])]
    index=0
    for j,(x,y) in enumerate(cols):
        assert x.denominator==y.denominator==1
        for u,v in cols[:j]:
            index=gcd(index,int(x*v-y*u))
            if index==1:
                return True
    return False
count=0
for d in range(21):
    for w in [[0]*d+[1]]+[[rng.randrange(-10**8,10**8) for _ in range(d)]+[1] for _ in range(12)]:
        for n in [4*(d+1),4*(d+1)+1]:
            assert test(w,n)
            count+=1
print('full index cases',count)

