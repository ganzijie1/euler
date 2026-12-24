"""Exact integer decompositions of reciprocal second differences."""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd,lcm
from functools import cache
from sympy import nextprime
from check_gamma_cubic_blocks import d,split


def bezout(a,b):
    x = pow(a,-1,b)
    return x,(1-x*a)//b


def plus(out,k,vec):
    for j,v in vec.items():
        out[j] += k*v


def E(D,n):
    if n%D==0:
        return {}
    if n%2==0:
        return {i:2*v for i,v in E(D//2,n//2).items()}
    b = defaultdict(int,{n//2:-D*D})
    plus(b,1,E(D//2,n//2))
    plus(b,1,E(D//2,n//2+1))
    return b


def scaled(n,q):
    H = 1<<q.bit_length()
    D1 = 4*H
    D = H*D1
    z,r = divmod(D*n,q)
    assert r!=0
    a,b = bezout(q-r,r)
    result = defaultdict(int)
    for y,c in zip(range(z-1,z+3),(a,b-2*a,a-2*b,b)):
        plus(result,c*H**2,E(D1,y))
        plus(result,-c*q,E(D,q*y))
    return result


@cache
def recipe(n):
    if n%2:
        return {n//2:2}
    p = 3
    while n%p==0:
        p = nextprime(p)
    q = nextprime(p)
    while n%q==0:
        q = nextprime(q)
    a,b = bezout(p,q)
    out = defaultdict(int)
    plus(out,a,scaled(n,p))
    plus(out,b,scaled(n,q))
    return {m:x for m,x in out.items() if x}


def e(n):
    return (n-1)*n*(n+1)//2


def value(v):
    return sum(F(c,d(i)) for i,c in v.items())


def reduce_r(R,r):
    J = 10*R.bit_length()
    L = lcm(*range(1,J+1))
    out = defaultdict(int,{R:round(d(R)*r)})
    coeff = defaultdict(int)
    for n,c in split(((m,e(m)) for m in range(R,10*R+1)),L*(r-value(out))):
        for a,z in split(((j,j) for j in range(1,J+1)),F(c,L)):
            if z:
                for t in range(1-a,a):
                    coeff[a*n+t] += z*(a-abs(t))
    for n,v in coeff.items():
        if v:
            plus(out,v,recipe(n))
    assert min(out)>=R//2
    return {n:v for n,v in out.items() if v}


if __name__=='__main__':
    for n in list(range(3,401))+[420,2310,30030]:
        assert value(recipe(n))==F(1,e(n)),n
    print('401 identities verified',flush=True)
    for R in (8,13,23,32):
        r=F(1,2*lcm(*range(1,2*R+1)))
        v=reduce_r(R,r)
        assert value(v)==r
        print(R,len(v),max(v),sum(map(abs,v.values())),flush=True)
