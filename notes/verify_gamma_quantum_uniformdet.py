from math import factorial
from random import Random
from flint import fmpq_poly as Poly, fmpq_mat as Mat, fmpq as F

def check(p,a,L):
    x=Poly([0,1])
    d=2*p
    falling=Poly([1])
    for k in range(p):
        falling *= x-k
    relations=[]
    for i in range(2*L-d+1):
        relations.append((falling**2)*(x-p)**i-(a-x)**2*x**i/F(p*p))
    moments=[]
    for i in range(d):
        moments.append(sum(F((a-p*j)**i,(factorial(a-p*j)*factorial(j))**2) for j in range(a//p+1)))
    g=Poly([1])
    rows=[]
    for k in range(L+1):
        reduced=g
        for i in range(g.degree()-d,-1,-1):
            reduced -= relations[i]*reduced[i+d]
        row=[reduced[j] for j in range(d)]
        b=a-p*k
        value=sum(F(p**(2*k),(factorial(b-p*j)*factorial(j))**2) for j in range(b//p+1))
        assert sum(u*v for u,v in zip(row,moments))==value
        rows.append(row)
        g=g*(a-x-p*k)**2
    rng=Random(a)
    patterns=[list(range(d)),list(range(L-d+1,L+1)),list(range(d-1))+[L]]
    patterns += [sorted(rng.sample(range(L+1),d)) for _ in range(15)]
    signs=[]
    for seq in patterns:
        det=Mat([rows[k] for k in seq]).det()
        assert det
        signs.append(1 if det>0 else -1)
    print(p,a,L,len(patterns),sum(signs))
for p in [3,5,7]:
    for L in [18,33,50]:
        check(p,p*L+7,L)
