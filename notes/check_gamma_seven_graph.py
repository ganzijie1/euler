"""Construct the integer solution and check it from raw coefficients."""
from math import gcd,lcm
from fractions import Fraction as F
from collections import defaultdict
from check_gamma_seven import d

V=(-151,7228,-41742,60544,0,-23868,0,-34816,32805)
W=(-454,16027,-56133,28816,0,56133,0,-43264)
B=(1,-42,207,-256,0,90)


def order(R):
    g = {m:[] for m in range(R,6*R+1)}
    for m in g:
        for j in (2*m,2*m+1,(3*m+1)//2):
            if j in g:
                assert gcd(d(m),d(j))>=36*R**3
                g[m].append(j)
                g[j].append(m)
    seq = [R]
    seen = {R}
    for m in seq:
        for j in g[m]:
            if j not in seen:
                seq.append(j)
                seen.add(j)
    assert len(seq)==len(g)
    return seq


def check(R,s,a):
    c = defaultdict(int)
    def add(block,m,k):
        for j,x in enumerate(block,1):
            c[m*j] += k*x
    H = [F(0)]
    for i in range(1,R+1):
        H.append(H[-1]+F(1,i))
    def harmonic(block,m):
        return sum(x*H[j*m-1] for j,x in enumerate(block,1))
    r = R.bit_length()-5
    u = 2**r
    assert 16*u<=R<32*u
    add(W,u,140*s*(r+1))
    add(W,2*u,-140*s*r)
    t = R//9
    delta = a-s*((r+1)*harmonic(W,u)-r*harmonic(W,2*u))
    v = harmonic(V,t)
    coeff = round(delta/v)
    add(V,t,140*coeff)
    delta -= coeff*v
    D = 1
    steps = []
    for m in order(R):
        q = d(m)//gcd(D,d(m))
        assert m==R or q*36*R**3<=d(m)
        D *= q
        if q>1:
            steps.append((m,q))
    assert D%lcm(*range(1,R+1))==0
    z = int(delta*D)
    for m,q in reversed(steps):
        h = D//d(m)
        b = z if m==R else (z*pow(h,-1,q)+q//2)%q-q//2
        add(B,m+1,b)
        add(B,m,-b)
        assert (z-b*h)%q==0
        z = (z-b*h)//q
        D //= q
    assert D==1 and z==0
    assert min(c)>=R//32 and max(c)<=36*R+6
    assert sum(c.values())==140*1125*s
    for k in (1,2,4):
        assert sum(F(v,i**k) for i,v in c.items())==0
    logs = defaultdict(int)
    L = lcm(*range(1,max(c)+1))
    y = total = 0
    for i in range(1,max(c)+1):
        if i in c:
            total += c[i]*y
            j = 2
            n = i
            while j*j<=n:
                while n%j==0:
                    logs[j] += c[i]
                    n //= j
                j += 1
            if n>1:
                logs[n] += c[i]
        y += L//i
    assert total==140*a*L and not any(logs.values())
    return sum(map(abs,c.values()))

if __name__=='__main__':
    for R in (32,63,107,128,191,257,500):
        print(R,[check(R,s,a) for s,a in [(0,1),(1,649),(7,4545),(-2,-1299)]])
