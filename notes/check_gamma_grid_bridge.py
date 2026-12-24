"""Check the integral crossing identity by polynomial division."""
from math import comb
from fractions import Fraction as F
from sympy import primerange

def interpolate(values,x):
    a=list(map(F,values))
    ans=F(0)
    b=F(1)
    for i in range(len(a)):
        ans+=a[0]*b
        b*=F(x-i)/(i+1)
        a=[v-u for u,v in zip(a,a[1:])]
    return ans


def bridge(h,p,r):
    # Last fine point on the left is 0. First coarse point on the right is r.
    assert 1<=r<=p
    scale=p**(1+h*(h-1)//2)
    # Interpolate the mismatch from its h values on the right coarse grid.
    for shift in range(1,h+1):
        b=[interpolate([int(i==j) for i in range(h)],F(shift-r,p))
           for j in range(h)]
        assert all((scale*x/p).denominator==1 for x in b)
        fine={shift:F(scale)}
        for i,x in enumerate(b):
            fine[r+i*p]=fine.get(r+i*p,0)-scale*x
        for i in range(-h,0):
            fine[r+i*p]=scale*interpolate(
                [int(j==i+h) for j in range(h)],F(shift-r,p)+h)
        for j in range(h):
            fine[1-h+j]=fine.get(1-h+j,0)-scale*interpolate(
                [int(k==j) for k in range(h)],shift+h-1)
        assert all(v.denominator==1 for v in fine.values())
        for side in (True,False):
            for k in range(h):
                assert sum(v*t**k for t,v in fine.items() if (t>0)==side)==0
        coarse={i:scale*x/p for i,x in enumerate(b)}
        for i in range(-h,0):
            coarse[i]=-scale*interpolate(
                [int(j==i+h) for j in range(h)],F(shift-r,p)+h)/p
        assert all(v.denominator==1 for v in coarse.values())
        for k in range(h):
            assert sum(v*t**k for t,v in coarse.items())==0
        for i,v in coarse.items():
            fine[r+i*p]=fine.get(r+i*p,0)+p*v
        assert fine[shift]==scale
        assert all(not v for t,v in fine.items() if t>0 and t!=shift)
        assert all(sum(v*t**k for t,v in fine.items())==0 for k in range(h))


if __name__=='__main__':
    tests=0
    for h in (6,8):
        for p in primerange(2,24):
            for r in range(1,p+1):
                bridge(h,p,r)
                tests+=h
    print(tests,'fine evaluations verified')
