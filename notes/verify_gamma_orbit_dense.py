from fractions import Fraction as Q
from math import prod, factorial
from itertools import combinations
from sympy import factorint
from flint import arb, ctx


def check(nodes):
    x = [a*a for a in nodes]
    n = len(x)
    span = nodes[-1]-nodes[0]
    common = factorial(span)*prod(range(2*nodes[0],2*nodes[-1]+1))
    d = [prod(a-b for b in x if b!=a) for a in x]
    assert all(common%v==0 for v in d)
    base = [a**(n-2)*(common//v) for a,v in zip(x,d)]
    assert sum(base)==0 and sum(a*b for a,b in zip(x,base))==common
    val = [factors[i] for i in nodes]
    c = None
    for p in set().union(*val):
        u = [v.get(p,0)*b for v,b in zip(val,base)]
        slope = sum(u)
        intercept = sum(a*b for a,b in zip(x,u))
        if slope:
            if c is not None and c*slope!=intercept:
                return False
            c = Q(intercept,slope)
        elif intercept:
            return False
    assert c is not None and c>=x[-1]
    w = [(a-c)*b/common for a,b in zip(x,base)]
    for j in range(n-1):
        assert sum(b/a**j for a,b in zip(x,w))==int(j==0)
    y = sum(b*(h[i]-Q(1,2*i)) for i,b in zip(nodes,w))
    assert arb.const_euler()>arb(y.numerator)/y.denominator
    return True


if __name__=='__main__':
    ctx.prec = 768
    factors = [{}]+[factorint(i) for i in range(1,2049)]
    h = [Q(0)]
    for i in range(1,2049):
        h.append(h[-1]+Q(1,i))
    for s in range(2,8):
        hits = [a for a in combinations(range(2,21),s) if check(a)]
        print(s,len(hits),hits[:4])
    for r in range(2,12):
        for k in range(1,13-r):
            assert check([2**j for j in range(k,k+r)])
