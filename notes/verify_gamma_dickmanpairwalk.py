import math
from fractions import Fraction as Q
import numpy as np
import sympy as sp
from scipy.optimize import linprog

def run(n,q,B):
    c=2/(3-2*q)
    powers=range(-1,n+1)
    target=[math.factorial(k+2)*c/(2*(k+c)) for k in powers]
    cycles=[(1,)]
    for i in range(1,B+1):
        for j in range(1,B+1):
            if math.gcd(i,j)>1:
                continue
            t=0
            seq=[]
            for k in range(i+j):
                seq.append(t)
                t=(t+i)%(i+j)
            for h in np.arange(0.1,3.6,0.1):
                step=h/i
                if step*j>11:
                    continue
                cycles.append(tuple(round(1000*math.exp(step*t)) for t in reversed(seq)))
    cycles[0]=(1000,)
    def col(w):
        edges=[Q(x,y) for x,y in zip(w,w[1:]+w[:1])]
        return [sum(x**k for x in edges) for k in powers]
    a=np.array([[sum((x/y)**k for x,y in zip(w,w[1:]+w[:1]))/float(m) for k,m in zip(powers,target)] for w in cycles]).T
    norm=a.max(axis=0)
    a/=norm
    result=linprog(np.random.default_rng(14).random(len(cycles)),A_eq=a,b_eq=np.ones(n+2),method='highs-ds')
    if not result.success:
        print(n,'no solution found')
        return
    words=[cycles[i] for i in np.where(result.x>0)[0]]
    V=sp.Matrix([col(w) for w in words]).T
    if V.cols!=V.rows:
        print('rank',n,V.cols)
        return
    weights=V.inv()*sp.Matrix(target)
    assert min(weights)>0 and V*weights==sp.Matrix(target)
    size=math.lcm(*[int(x.q) for x in weights])
    reps=[int(size*x) for x in weights]
    assert sum(len(w)*r for w,r in zip(words,reps))==size
    print(n,q,size.bit_length(),len(words))

for n in range(7,13):
    run(n,Q(577,1000),18)
