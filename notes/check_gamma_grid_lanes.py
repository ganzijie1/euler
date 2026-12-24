"""Sparse exact elimination with primitive integer rows."""
from math import gcd,comb
from check_gamma_grid_exact import aligned


def primitive(v):
    d=gcd(*v.values())
    if d>1:
        return {i:t//d for i,t in v.items()}
    return v


def reduce_row(v,piv):
    while v:
        k=min(v)
        if k not in piv:
            return v
        row=piv[k]
        d=gcd(v[k],row[k])
        a,b=v[k]//d,row[k]//d
        if b!=1:
            v={i:b*t for i,t in v.items()}
        for i,t in row.items():
            s=v.get(i,0)-a*t
            if s:
                v[i]=s
            else:
                v.pop(i,None)
        if abs(b)>1:
            v=primitive(v)
    return v


def test(k=3,first=True):
    Q=2520
    piv={}
    for l,v in enumerate(aligned(Q,k,first)):
        w=reduce_row({i:t for i,t in enumerate(v) if t},piv)
        if w:
            piv[min(w)]=primitive(w)
        if l%500==0:
            print(l,len(piv),flush=True)
    print('rank',len(piv),flush=True)
    for d in (2,3):
        count=0
        bad=[]
        for x in range(420-2*k*d+1):
            if x%d==0 or x<210<x+2*k*d:
                continue
            v={6*(x+i*d):(-1)**i*comb(2*k,i) for i in range(2*k+1)}
            if reduce_row(v,piv):
                bad.append(x)
            count+=1
        print(k,first,d,count,len(bad),bad[:12],flush=True)
        assert not bad

if __name__=='__main__':
    test()
    test(4,False)
