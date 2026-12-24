"""Check the two multipliers, the congruences and the four inverse moments."""
from math import prod, factorial, comb, gcd, lcm
from collections import defaultdict
from fractions import Fraction as F


def block(d,m,h):
    v = defaultdict(int)
    for j in range(m,m+h+1):
        b = (-1)**(j-m+1)*comb(h,j-m)*(j*(j+1))**4
        if d==3:
            b *= 3*j+2
        v[d*j] += b
        v[j] -= b
        v[d*(j+1)] -= b
        v[j+1] += b
    return v


def T(d,m,h):
    C = F(1,256) if d==2 else F(16,3**8)
    return C*d**h*factorial(h)/prod(d*j+1 for j in range(m,m+h+1))


def check(N,h):
    delta = F(13,lcm(*range(1,N+1)))
    b = N.bit_length()-1
    u = 2**(h-8+h-h.bit_count())
    step = 2**(b+4)
    m = 10*N+((-pow(3,-1,step)-10*N)%step)
    t = T(3,m,h)
    frac = delta/t
    modulus = (u/t).numerator
    modulus &= -modulus
    a = (frac.numerator*pow(frac.denominator,-1,modulus)+modulus//2)%modulus-modulus//2
    reps = [(3,m,a)]
    rem = (delta-a*t)/u
    assert rem.denominator%2
    D = 1
    stages = []
    for j in range(N,300*N+1):
        d = u/T(2,j,h)
        assert d.denominator==1
        d = int(d)
        q = d//gcd(D,d)
        D *= q
        if q>1:
            stages.append((j,d,q))
        assert j==N or q<=2*j+2*h+1
    assert D%rem.denominator==0
    z = int(rem*D)
    for j,d,q in reversed(stages):
        coeff = D//d
        x = z if j==N else (z*pow(coeff,-1,q)+q//2)%q-q//2
        reps.append((2,j,x))
        assert (z-x*coeff)%q==0
        z = (z-x*coeff)//q
        D //= q
    assert z==0
    v = defaultdict(int)
    for d,m,a in reps:
        if a:
            for i,c in block(d,m,h).items():
                v[i] += a*c
    assert min(v)>=N and max(v)<=1000*N
    for k in range(5):
        assert sum(F(c,i**k) for i,c in v.items())==0
    logs = defaultdict(int)
    total = 0
    L = lcm(*range(1,max(v)+1))
    harmonic = 0
    for i in range(1,max(v)+1):
        if i in v:
            total += v[i]*harmonic
            n = i
            j = 2
            while j*j<=n:
                while n%j==0:
                    logs[j] += v[i]
                    n //= j
                j += 1
            if n>1:
                logs[n] += v[i]
        harmonic += L//i
    assert not any(logs.values()) and F(total,L)==delta
    print(N,h,len(reps),max(abs(x).bit_length() for x in v.values()))


if __name__=='__main__':
    for N in (8,11,16,23,32):
        for h in sorted({8,N}):
            check(N,h)
