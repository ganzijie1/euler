from collections import Counter
from sympy import primerange, factorint


def build(p,choices):
    weights=Counter()
    def add(x,c):
        assert 0<x<p
        weights[min(x,p-x)]+=c
    def central(t,c):
        k=2*t-1
        x=round((p/(2*t)+p/k)/2)
        v=2*t*x-p
        assert 0<v<x
        add(k*v,c)
        add(v,-c)
        add(k*x,-c)
        add(t*x,c)
    y=1
    add(1,2)
    H=0
    while y!=p-1:
        z=2*y%p
        if 2*y>p:
            add(y,2)
            add(z,-2)
            H-=1
        else:
            H+=1
        y=z
    assert all(i%2 for i,x in weights.items() if x)
    central(2,-H)
    for v,t in choices.items():
        x=(p+v)//(2*t)
        assert 2*t*x==p+v and x>v
        c=weights[v]
        add(v,-c)
        add((2*t-1)*v,c)
        add((2*t-1)*x,-c)
        add(t*x,c)
        central(t,-c)
    return {i:x for i,x in weights.items() if x}


def verify(p,choices):
    w=build(p,choices)
    assert sum(w.values())==2
    assert min(w)>max(choices,default=0)
    fac=Counter()
    for i,x in w.items():
        for m in (i,p-i):
            for q,v in factorint(m).items():
                fac[q]+=v*x
    assert not any(fac.values())
    return len(w),min(w),sum(map(abs,w.values()))


if __name__=='__main__':
    results=[]
    for p in primerange(101,1600):
        if p%8==3:
            results.append(verify(p,{}))
    print(len(results))
    for choices in [{1:3},{1:5,3:7},{1:7,3:11,5:13}]:
        for p in primerange(20*max(choices.values())**2,200000):
            if p%8==3 and all((p+v)%t==0 for v,t in choices.items()):
                print(p,choices,verify(p,choices))
                break
