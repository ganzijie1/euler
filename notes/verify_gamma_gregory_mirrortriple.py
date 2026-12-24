from collections import Counter
from sympy import primerange, factorint


def build(p):
    def relation(v):
        assert 0<v<p/3 and v%2
        y=(p+v)//2
        z=(p+3*v)//2
        if y%2==0:
            return [(3*v,1),(y,1),(3*y//2,-1)]
        return [(3*v,1),(3*((p-y)//2),1),(z,-1)]
    def pivot(even):
        near=p//(7 if even else 5)
        return min((v for v in range(near-4,near+5) if v%2 and
                    ((p+v)%4==0)==even),key=lambda v:abs(v-p/(7 if even else 5)))
    def add(x,c):
        assert 0<x<p
        w[min(x,p-x)]+=c
    def change(v,c):
        for x,t in relation(v):
            add(x,c*t)
    w=Counter()
    y=1
    add(1,2)
    H=0
    while y!=p-1:
        z=2*y%p
        if y*2>p:
            H-=1
            add(y,2)
            add(z,-2)
        else:
            H+=1
        y=z
    old=w
    w=Counter()
    a=pivot(True)
    add(a,H)
    change(a,-H)
    for i,c in old.items():
        if not c:
            continue
        assert i%2
        while i*7<p:
            a=pivot((p+i)%4==0)
            add(a,c)
            change(a,-c)
            for x,t in relation(i)[1:]:
                add(x,t*c)
            i*=3
        add(i,c)
    return {i:t for i,t in w.items() if t}


def check(p):
    w=build(p)
    assert min(w)>=p/7-6
    assert sum(w.values())==2
    factors=Counter()
    for i,t in w.items():
        for m in (i,p-i):
            for r,v in factorint(m).items():
                factors[r]+=v*t
    assert not any(factors.values())
    return min(w),len(w),sum(map(abs,w.values()))


if __name__=='__main__':
    rows=[(p,check(p)) for p in primerange(101,5000) if p%8==3]
    print(len(rows),rows[-3:])
