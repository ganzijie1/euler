from fractions import Fraction as F
from math import comb


def v(x):
    return (x & -x).bit_length()-1


data = {}
for x in range(1, 129):
    a, b = F(0), F(1,2)
    r, t = 2*x, 2*x*x
    h = sum(F((-1)**(k-1),k) for k in range(1,x))
    for n in range(1, 129):
        value = h-(-1)**x*(F(1,2*x)+a/r)
        assert n*r == sum(2**j*j*comb(n,j)*comb(x,j) for j in range(1,min(n,x)+1))
        assert v(r) == (1+v(x) if n%2 else 1 if x%2 else 2*v(x)+v(n))
        assert abs(b/t-a/r) == F(2*x,n*(n+1)*r*t)
        if n >= x:
            data[n,x] = value
        else:
            assert data[x,n] == value
        if n >= x and x%2 == n%2 == 0:
            levels = [2*(v(x)+v(n)), (n-1).bit_length()-1, (x-1).bit_length()-1]
            e = max(levels)
            assert (v(value.denominator)==e) == (levels.count(e)%2 == 1)
            assert v(value.denominator)<=e
        a,b = b,(2*x*b+n*a)/(n+2)
        r,t = t,(2*x*t+n*r)//(n+2)
print('16384 pairs checked')
