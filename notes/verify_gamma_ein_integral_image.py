"""Verify integer lifts of both integral coordinates."""
from math import prod, factorial, lcm
from fractions import Fraction as Q
from sympy import primerange
from sympy.ntheory.modular import crt

def integral(u,v):
    return (sum(factorial(j)*a+v[j]*sum(factorial(j)//i for i in range(1,j+1)) for j,a in enumerate(u)),
            sum(factorial(j)*b for j,b in enumerate(v)))

def local(d,p,coord):
    h = sum(p**i<=d for i in range(1,d+1))
    J = [0]+list(range(p*(2*h+1),d+1,p))
    u,v = [Q(0)]*(d+1),[Q(0)]*(d+1)
    for j in J:
        v[j] = Q(prod(J[1:]),prod(j-k for k in J if j!=k))**2
        u[j] = -2*v[j]*sum(Q(1,j-k) for k in J if j!=k)
    w,z = [j*u[j]+v[j] for j in range(d+1)],[j*v[j] for j in range(d+1)]
    A,B = integral(u,v)
    C,D = integral(w,z)
    det = A*D-B*C
    assert det.numerator%p and det.denominator%p
    i,k = [(D,-B),(-C,A)][coord]
    return [(i*a+k*b)*lcm(*range(1,d+1))**12/det for a,b in zip(u+v,w+z)]

def check(d,coord):
    M = factorial(d)**2
    L = lcm(*range(1,d+1))**12
    mods,cols = [],[]
    for p in primerange(2,d+1):
        q=1
        while M%(q*p)==0:
            q *= p
        mods.append(q)
        cols.append([x.numerator*pow(x.denominator,-1,q)%q for x in local(d,p,coord)])
    vec = [int(crt(mods,cs,symmetric=True)[0]) for cs in zip(*cols)]
    u,v = vec[:d+1],vec[d+1:]
    A,B=integral(u,v)
    u[0] += L*(coord==0)-A
    v[0] += L*(coord==1)-B
    assert integral(u,v)==(L*(coord==0),L*(coord==1))
    for n in range(2*d+2):
        value = sum(j**n*u[j]+(n*j**(n-1)*v[j] if n else 0) for j in range(d+1))
        assert value%M==0

if __name__=='__main__':
    for d in (2,5,12,30,64,100):
        for c in (0,1):
            check(d,c)
        print(d,'OK')
