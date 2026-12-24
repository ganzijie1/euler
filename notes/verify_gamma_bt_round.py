from fractions import Fraction as F
from math import comb, factorial, gcd, isqrt, lcm
from verify_gamma_bt_adaptive import image, h, evaluate


def central(i, j):
    if j == 0:
        return 2
    if j > i:
        return 0
    return comb(i+j, 2*j)+comb(i+j-1, 2*j)


def vector(n, j, endpoint, size=None):
    m = size or n+1
    def f(i):
        return (i*i-endpoint**2)*central(i, j)
    return [(-1)**(i-1)*comb(2*m, m-i)*(4**n*f(i)-f(2*i))
            for i in range(1, m+1)]


def verify_lift(n, values):
    m = n+1
    level = m.bit_length()
    common = lcm(*(x.denominator for x in values))
    y = [int(common*(x-values[0])) for x in values]
    step = gcd(*(u*(j*j-1)-v*(i*i-1) for i,u in enumerate(y,1)
                 for j,v in enumerate(y,1)))//gcd(*y)
    assert factorial(2*m) % step == 0
    poly = [1]
    for i in range(1, m-1):
        poly = [a-i*i*b for a,b in zip(poly+[0],[0]+poly)]
    tv = -sum(F(k*poly[k], 4**((level-1)*k)*(4**k-1)) for k in range(1,n))
    assert tv > 0
    star = lcm(*range(1, 2*m+1))
    bound = star*(2*m-1)*2**(4*(level-1))*comb(2*m,m)
    for p in range(3, 2*m-2, 2):
        if any(p%q == 0 for q in range(2, isqrt(p)+1)):
            continue
        d = next(j for j in range(1,n) if pow(4,j,p)==1)
        x = (4**d-1)*tv
        assert x.numerator*pow(x.denominator,-1,p)%p == d
        while d*p < n:
            bound *= p
            d *= p
    assert bound % step == 0
    vec = []
    for i in range(1,m+1):
        v = sum(k*poly[k]*i**(2*(n-k)) for k in range(1,n))
        v = F((-1)**(n+i-1)*2*v, factorial(m-i)*factorial(m+i))
        assert (2*(2*m-1)*star*v).denominator == 1
        vec.append(v)
    assert sum(vec) == 0
    assert sum(i*i*v for i,v in enumerate(vec,1)) == 0
    assert sum(v*x for v,x in zip(vec,values)) != 0
    return step


def test(n):
    m = n+1
    level = m.bit_length()
    endpoint = 2**level
    data = {i: h(2*i)-h(i) for i in range(1, m+1)}
    values = [evaluate([j for j in data if j != i], data, level)
              for i in data]
    total = 0
    for j in range(1, n-1):
        v = vector(n, j, endpoint)
        assert sum(v) == 0
        assert sum(c*x for c, x in zip(v, values)) == 0
        total += sum(map(abs, v))
    assert total <= 4*m*m*(4**n*5**m+9**m)
    print(n, image(values)[2], total.bit_length(), verify_lift(n, values), flush=True)


if __name__ == "__main__":
    for n in list(range(3, 33))+[40,48]:
        test(n)
