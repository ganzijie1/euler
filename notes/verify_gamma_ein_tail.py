from math import factorial,lcm,comb
from fractions import Fraction as F
from flint import fmpq_poly as Poly, fmpq as Q
from sympy import primerange

def value(x,p):
    if not x:
        return 10**10
    v=0
    while x%p==0:
        v+=1
        x//=p
    return v

tests=0
for L in range(1,161):
    M=factorial(L)*lcm(*range(1,L+1))
    v=[0]
    for n in range(1,L+1):
        e=0
        for j in range(L,0,-1):
            e=(e+(-1)**(j-1)*(M//(j*factorial(j))))*n
        v.append(e)
    cols=[]
    while len(v)>1:
        v=[b-a for a,b in zip(v,v[1:])]
        cols.append(v[0])
    for p in primerange(2,20):
        top=-10**9
        h=value(M,p)
        for k,y in enumerate(cols[::-1]):
            top=max(top,h-value(y,p))
            assert F(p)**(top*p)*(16*p*p*(k+2*p+2)**5)**p>=p**(k+1)
            tests+=1
    if L<=32:
        t=Poly([0]+[Q(1,i) for i in range(1,L+2)])
        # Generate sum t^i/(L-i) independently.
        A=Poly([1])
        for i in range(2,L+1):
            A=(A*t).truncate(L)+Q(1,i)
        Z=Poly([Q((-1)**(L-i-1)*cols[L-i-1],M) for i in range(L)])
        div=Poly([Q(1,i) for i in range(1,L+1)])
        rhs=Z*Poly([1,-1])
        for j in range(L+1):
            rhs=(rhs*div).truncate(L)
        assert rhs==A
print(tests,'width inequalities, 32 series checks')
