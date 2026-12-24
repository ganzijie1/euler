from collections import defaultdict
from math import prod
from fractions import Fraction as F
from sympy import factorint, primerange
from verify_gamma_betacost import mul


def interpolate(grid):
    for m in grid:
        v = [F(m**(len(grid)-1),prod(m-i for i in grid if i!=m))]
        for x in grid:
            if m!=x:
                v = mul(v,[1,-x])
        yield m,v


def nu(p,n):
    h = min(n-1,p-2)
    w = defaultdict(F,{1:F(1)})
    if h:
        grid = [i for i in range(1,3*h+5,3) if i%p][:h+1]
        for m,c in interpolate(grid):
            for j in range(1,h+1):
                g = next(t for t in grid if pow(t,j,p)!=1)
                v = c[j]/(F(1,g**j)-1)
                w[g*m] -= v
                w[m] += v
    if h<n-1:
        grid = []
        f = 1 if p==2 else 2
        t = 1
        while len(grid)<n:
            target = min(n,len(grid)+(p-1)*t//f)
            for i in range((t*p+f-1)//f):
                if (1+3*i)%p:
                    grid.append(t*(1+3*i))
                if len(grid)==target:
                    break
            assert len(grid)==target
            t *= p
        v = {j:sum(a/i**j for i,a in w.items())/(F(1,2**j)-1) for j in range(h+1,n)}
        for m,c in interpolate(grid):
            z = sum(c[j]*v[j] for j in v)
            w[2*m] -= z
            w[m] += z
    return {m:x for m,x in w.items() if x}


def verify(p,n):
    w=nu(p,n)
    assert max(w)<=24*n*n and all(m%3 and x.denominator%p for m,x in w.items())
    assert sum(w.values())==1
    assert all(sum(a/i**j for i,a in w.items())==0 for j in range(1,n))
    logs=defaultdict(F)
    for i,x in w.items():
        for q,j in factorint(i).items():
            logs[int(q)] += int(j)*x
    assert not any(logs.values())


if __name__=='__main__':
    count=0
    for p in primerange(2,45):
        if p==3:
            continue
        for n in list(range(1,13))+[17,25,33]:
            verify(p,n)
            count+=1
    print(count,'local constructions verified')
