from fractions import Fraction as Q
from math import lcm,prod,gcd
from sympy import factorint
from random import Random


def run(nodes,d):
    x = [n*n for n in nodes]
    c = [Q(a**d,prod(a-b for b in x if a!=b)) for a in x]
    den = lcm(*(t.denominator for t in c))
    weights = [int(t*den) for t in c]
    assert gcd(*weights)==1
    assert all(sum(Q(t,a**j) for t,a in zip(weights,x))==0 for j in range(1,d+1))
    powers = {(p,k) for n in nodes for p,e in factorint(n).items() for k in range(1,e+1)}
    total = exact = 0
    for p,e in powers:
        subset = [i for i,n in enumerate(nodes) if n%p**e==0]
        r = len(subset)
        if r>d:
            continue
        for h in range(r+2):
            v = sum(weights[i]*x[i]**h for i in subset)
            modulus = p**(2*(d+1-r+e*h))
            assert v%modulus==0
            total+=1
            exact+=v%(modulus*p)!=0
    return total,exact


if __name__=='__main__':
    rng = Random(1729)
    cases = [run(sorted(rng.sample(range(1,150),s)),s-d)
             for s in range(4,25) for d in (1,2,3) for _ in range(8)]
    print(len(cases),sum(t[0] for t in cases),sum(t[1] for t in cases))
