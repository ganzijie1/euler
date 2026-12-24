"""Test exact grouped CRT with independently selected finite cutoffs."""
from math import gcd, lcm
from collections import defaultdict
from fractions import Fraction as F
from check_gamma_cubic_blocks import d,split,order


def run(R,T,Y,s,a,J=None):
    prune = J is not None
    J = J or T
    H = 16*J
    assert Y*Y > R and H.bit_count()==1
    largest = [1]*(6*(R+1)*max(H,16*T)+1)
    for p in range(2,len(largest)):
        if largest[p]==1:
            for n in range(p,len(largest),p):
                largest[n] = p
    k = R.bit_length()-2
    u0 = 2**k
    w = defaultdict(int,{u0:s*(k+1),2*u0:-s*k})
    b = defaultdict(int)
    keep = set()
    r = F(-a)
    for i,c in w.items():
        r -= F(c,2*i)
        for n in range(1,i+1):
            r += F(c,n)
            if largest[n]<=Y:
                continue
            t = (R+n-1)//n
            for u in range(T,2*T):
                m = u*t*n
                if max(largest[m+1],largest[2*m+1])<=Y:
                    assert F(c,n)==F(4*u*t*c,d(m))-F(u*t*c,m+1)+F(4*u*t*c,2*m+1)
                    b[m] += 4*u*t*c
                    break
            else:
                keep.add(largest[n])
    r -= sum(F(v,d(n)) for n,v in b.items())
    first = len(b)
    stages = {}
    paths = {m:{m} for m in range(R,6*R+1)}
    def add_path(m,n):
        while n>m:
            paths[m].add(n)
            n //= 2
        assert n==m
    if prune:
        D = r.denominator
        for p in range(2,10*R*T+1):
            if D==1:
                break
            if D%p:
                continue
            q = 1
            while D%p==0:
                D //= p
                q *= p
            keep.add(p)
            n = ((R+q-1)//q)*q
            m = n
            while m>=2*R:
                m //= 2
            add_path(m,n)
        assert D==1
    for m in order(R):
        stages[m] = [(n,d(n)) for i in range(H.bit_length()-1)
                     for n in range(m<<i,(m+1)<<i)]
        for j in (2*m,2*m+1,(3*m+1)//2):
            if j>6*R:
                continue
            if j==2*m or j==2*m+1:
                start = H*j//2
            else:
                start = max(H*m//2,(H*j+2)//3)
            common = range(start,start+J)
            selected = [x for x in common if largest[x]<=Y][:3]
            if len(selected)<3:
                selected = list(range(start,start+3))
                for z in range(start,start+3):
                    while z>1:
                        if largest[z]>Y:
                            keep.add(largest[z])
                        z //= largest[z]
            if prune:
                for z in selected:
                    if j in (2*m,2*m+1):
                        add_path(m,z//2)
                        add_path(j,z//2)
                    else:
                        add_path(m,z)
                        add_path(j,(3*z)//2)
    if prune:
        stages = {m:[(n,d(n)) for n in sorted(paths[m])] for m in stages}
    def strip(n):
        res = n
        while n>1:
            q = largest[n]
            if q>Y and q not in keep:
                res //= q
            n //= q
        return res
    groups = {m:lcm(*(4*strip(i)*strip(i+1)*strip(2*i+1) for i,v in terms))
              for m,terms in stages.items()}
    for m in groups:
        for j in (2*m,2*m+1,(3*m+1)//2):
            if j in groups:
                assert gcd(groups[m],groups[j])>=R**3
    active = 0
    for m,x in split(groups.items(),r):
        active += 1
        for j,v in split(stages[m],F(x,groups[m])):
            b[j] += v
    for j,x in b.items():
        w[j] += x
        w[j+1] -= x
        w[2*j] -= x
        w[2*j+2] += x
    assert sum(w.values())==s
    logs = defaultdict(int)
    L = 2*lcm(*range(1,max(w)+1))
    total = acc = 0
    for n in range(1,max(w)+1):
        acc += L//n
        if n not in w:
            continue
        total += w[n]*(acc-L//(2*n))
        i = n
        while i>1:
            logs[largest[i]] += w[n]
            i //= largest[i]
    assert total==a*L and not any(logs.values())
    print(R,T,Y,first,len(keep),active,sum(map(abs,w.values())),flush=True)


if __name__=='__main__':
    for R in (48,75,127,193):
        for T in (4,8):
            run(R,T,R//4,71,41)
