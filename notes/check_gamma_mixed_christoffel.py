"""Rational checks for endpoint minimization and gamma brackets."""
from fractions import Fraction as Q
from math import prod

def g(n):
    return sum((Q(1,i) for i in range(1,n+1)), Q(-1,2*n))

def r(n):
    a = Q(4,3)+Q(2,24*n*n+24*n+3)
    return a*(2*g(2*n)-g(n)-g(4*n))-(g(2*n)-g(n))

def rise(d):
    return prod(range(d,d+4))

def opt(d):
    m = [r(i+1) for i in range(2*d+1)]
    rows = [[m[i+j] for j in range(d+1)]+[-1,0] for i in range(d+1)]
    rows.append([1]*(d+1)+[0,1])
    for i in range(d+2):
        a = rows[i][i]
        rows[i] = [Q(x,a) for x in rows[i]]
        for j in range(d+2):
            if j!=i:
                rows[j]=[x-rows[j][i]*y for x,y in zip(rows[j],rows[i])]
    c = [row[-1] for row in rows[:-1]]
    assert sum(c)==1
    v = rows[-1][-1]
    assert all(sum(c[j]*m[i+j] for j in range(d+1))==v for i in range(d+1))
    return v

lo = sum(Q(2,(2*i+1)*3**(2*i+1)) for i in range(80))
hi = lo+Q(9,4*3**161)
prev = r(1)
for d in range(1,25):
    v = opt(d)
    assert v < prev
    prev = v
    lower = Q(3,64*rise(d+1)*rise(d+2))*(1+Q(12,11*(d+3)))
    upper = Q(3,64*rise(d)*rise(d+1))*(1-Q(1,13*(d+2)))
    assert lower < lo+v < hi+v < upper
    if d in (1,4,8,12,16,20,24):
        print(d, float((lo+v)*64*d**8/3),v.denominator.bit_length())
