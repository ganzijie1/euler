from math import gcd, lcm, prod
from fractions import Fraction
from sympy import primerange


def units(q,p,count):
    out=[]
    j=1
    while len(out)<count:
        if j%q:
            out.append(j)
        j+=p
    return out


def layer_nodes(p,q,k):
    left=k+1
    d=1
    out=[]
    while left:
        size=min((q-1)*d,left)
        out.extend(d*i for i in units(q,p,size))
        left-=size
        d*=q
    return out


def weights(nodes):
    k=len(nodes)-1
    return [Fraction(i**k,prod(i-j for j in nodes if i!=j)) for i in nodes]


def verify(p,k):
    a=[n for n in range(1,2*k+5) if n%p][:k+1]
    tests=[a, [1+i*p for i in range(k+1)]]
    tests.extend(layer_nodes(p,q,k) for q in primerange(2,k+1) if p!=q)
    common=0
    for nodes in tests:
        assert len(set(nodes))==k+1 and max(nodes)<=2*p*(k+1)**2
        assert all(i%p for i in nodes)
        w=weights(nodes)
        assert sum(w)==1
        assert all(sum(v/n**j for n,v in zip(nodes,w))==0 for j in range(1,k+1))
        common=gcd(common,lcm(*(v.denominator for v in w)))
    e=0
    t=p-1
    while t<=k:
        e+=k//t
        t*=p
    assert common==p**e
    return len(tests)


if __name__=='__main__':
    print(sum(verify(p,k) for p in (5,7,11) for k in range(2,35)))
