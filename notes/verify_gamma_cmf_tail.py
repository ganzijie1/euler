from math import comb, factorial as f, prod, gcd, lcm
from fractions import Fraction as F
from random import Random
rng=Random(103)
count=0
for r in range(3,8):
    for n in range(1,21):
        A=[0]+sorted(n*rng.randint(1,4) for _ in range(r-2))
        B=[n,n]+[n*rng.randint(1,4) for _ in range(r-2)]
        g=A[1]
        N=[x+g for x in B]
        delta=[x-g for x in A[1:]]
        E=lcm(*range(1,max(N+A)+1))
        t=[F((-1)**j*f(j)*prod(comb(x,j) for x in N),comb(g-1,j)*prod(comb(x+j,j) for x in delta))
           for j in range(g)]
        kappa=F((-1)**g*prod(comb(g+x,g) for x in delta),g*f(g)*prod(comb(x,g) for x in N))
        J=lambda j:prod(x-j for x in N)
        for j in range(g):
            assert E**r%(t[j]/f(j)).denominator==0
            assert t[j]*(j-g)*prod(j+x for x in delta)==(J(j-1)*t[j-1] if j else 0)
            m=g-j
            ratio=F((-1)**m*f(m-1)*prod(f(x) for x in B+A),prod(f(x+m) for x in B)*prod(f(x-m) for x in A[1:]))
            assert ratio==kappa*t[j]
        Y=[sum(t[j]*j**h for j in range(g)) for h in range(r)]
        Z=[a*E**r for a in Y]
        assert all(a.denominator==1 for a in Z)
        assert E**(4*r)%gcd(f(g),*(int(a) for a in Z))==0
        count+=1
print(count,'tail, recurrence, gcd tests')
