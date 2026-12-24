"""Verify the grouped correction on raw harmonic sums."""
from math import lcm, gcd
from collections import defaultdict
from fractions import Fraction as F
from check_gamma_seven_graph import order


def d(n):
    return 4*n*(n+1)*(2*n+1)


def split(terms,r):
    D = 1
    steps = []
    for key,den in terms:
        q = den//gcd(D,den)
        D *= q
        if q>1:
            steps.append((key,den,q))
    assert D%r.denominator==0
    z = int(r*D)
    for key,den,q in reversed(steps):
        u = D//den
        x = z if D==q else (z*pow(u,-1,q)+q//2)%q-q//2
        assert (z-x*u)%q==0
        z = (z-x*u)//q
        D //= q
        if x:
            yield key,x
    assert D==1 and z==0


def check(R,s,a):
    k = R.bit_length()-2
    n = 2**k
    w = defaultdict(int)
    w[n] = s*(k+1)
    w[2*n] = -s*k
    def U(n):
        return sum(F(1,i) for i in range(1,n+1))-F(1,2*n)
    r = s*((k+1)*U(n)-k*U(2*n))-a
    levels = {}
    groups = {}
    for m in order(R):
        levels[m] = [(j,d(j)) for q in (1,2,4) for j in range(m*q,(m+1)*q)]
        groups[m] = lcm(*(v for _,v in levels[m]))
    b = defaultdict(int)
    for m,x in split(groups.items(),r):
        if m!=R:
            assert abs(F(x,groups[m]))<F(1,R**3)
        for j,v in split(levels[m],F(x,groups[m])):
            b[j] += v
    assert sum(F(x,d(j)) for j,x in b.items())==r
    for j,x in b.items():
        w[j] += x
        w[j+1] -= x
        w[2*j] -= x
        w[2*j+2] += x
    assert sum(w.values())==s
    assert min(w)>=R//4 and max(w)<=48*R+8
    L = 2*lcm(*range(1,max(w)+1))
    H = A = 0
    logs = defaultdict(int)
    for j in range(1,max(w)+1):
        H += L//j
        if j in w:
            A += (H-L//(2*j))*w[j]
            i = j
            f = 2
            while f*f<=i:
                while i%f==0:
                    logs[f] += w[j]
                    i //= f
                f += 1
            if i>1:
                logs[i] += w[j]
    assert A==L*a and not any(logs.values())
    return sum(map(abs,w.values())),sum(v!=0 for v in w.values())


if __name__=='__main__':
    for R in (8,17,46,100,191,257,512):
        print(R,[check(R,s,a) for s,a in ((0,1),(1,0),(71,41),(228,132))])
