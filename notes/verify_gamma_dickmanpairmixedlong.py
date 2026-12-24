from fractions import Fraction as Q
from math import comb, factorial, gcd
from random import Random

def V(d,b):
    return sum(Q(comb(d,j)*b**j,factorial(j-1)) for j in range(1,d+1))
def test(a,M,b):
    W=[(Q(1),Q(0)),(Q(0),Q(1))]
    for d in range(a+1,M):
        W.append(tuple((2+Q(b,d))*v-u for u,v in zip(*W[-2:])))
    Y=V(a,b),V(a+1,b)
    assert sum(t*s for t,s in zip(W[-1],Y))==V(M,b)
    L=1
    for p in range(2,b+1):
        if b%p==0 and all(p%k for k in range(2,p)):
            power=p
            while power<=M:
                L*=p
                power*=p
    for case in range(8):
        U=[sum(t*s for t,s in zip(col,weights)) for weights in [[rng.randrange(-8,9) for _ in W]] for col in zip(*W)]
        S=sum(t*s for t,s in zip(U,Y))
        if case%2:
            scale=S.denominator
            U=[v*scale for v in U]
            S*=scale
        q=S.denominator
        assert all((L*v*(q//gcd(factorial(a),q))).denominator==1 for v in U)
rng=Random(41)
count=0
for a in [2,5,7,12,20,31]:
    for M in [a+2,3*a,5*a+1]:
        for b in [1,2,3,4,6,8,10,12,15,30,36,42]:
            test(a,M,b)
            count+=8
print(count)
