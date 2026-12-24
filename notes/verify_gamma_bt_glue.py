from fractions import Fraction as F
from itertools import combinations
from math import lcm
from verify_gamma_bt_adaptive import image, evaluate, h
from verify_gamma_dickmanrecipbinet import interpolant, value
from verify_gamma_bt_round import vector


def columns(n, level=None):
    size = n+2
    level = level or size.bit_length()
    poly = interpolant(size)
    base = value(poly, level)
    x = {i:F(1,i*i) for i in range(1,size+1)}
    prod = [1]
    for i in x:
        prod = [a-i*i*b for a,b in zip(prod+[0],[0]+prod)]
    moments = [F(level)] + [F(-1,4**((level-1)*k)*(4**k-1)) for k in range(1,size)]
    den = lcm(*(a.denominator for a in moments))
    ints = [int(a*den) for a in moments]
    removed = {}
    for i in x:
        total = 0
        v = 0
        for k in range(size):
            v = prod[k]+v*i*i
            total += v*ints[k]
        removed[i] = F(total,den*v)
    t = poly[-1]
    slope = poly[-2]+t*sum(x.values())
    return {(i,j):base+t*removed[i]+(slope-t*x[i])*(removed[i]-removed[j])/(x[i]-x[j])
            for i,j in combinations(x,2)}


def test(n):
    vals = columns(n)
    size = n+2
    level = size.bit_length()
    if n <= 10:
        data = {i:h(2*i)-h(i) for i in range(1,size+1)}
        for pair,val in vals.items():
            assert val == evaluate([i for i in data if i not in pair],data,level)
    if n <= 18:
        for j in range(1,n-1):
            v = vector(n,j,2**level,size)
            for omit in range(1,size+1):
                coeff = {(min(i,omit),max(i,omit)):c*(omit**2-i**2)
                         for i,c in enumerate(v,1) if i!=omit}
                assert sum(coeff.values()) == 0
                assert sum(c*vals[key] for key,c in coeff.items()) == 0
    return image(list(vals.values()))


if __name__ == "__main__":
    for n in range(3,81):
        u,v,index = test(n)
        if index != 1 or n%10 == 0:
            print(n,index,u,v,flush=True)
