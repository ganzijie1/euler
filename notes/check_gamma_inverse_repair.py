from fractions import Fraction as F
from math import comb, lcm, prod, isqrt


def check(n, s):
    h = [F()]
    for i in range(1, n+1):
        h.append(h[-1]+F(1,i))
    for i in range(1, n+1):
        h[i] -= F(1,2*i)
    value = sum(h)
    threshold = 16*s+8
    powers = {}
    for p in range(3,n,2):
        if all(p%j for j in range(2,isqrt(p)+1)):
            q = p
            while q < n:
                if q > threshold:
                    powers[q] = p
                q *= p
    changed = higher = 0
    for q,p in sorted(powers.items(),reverse=True):
        b = (q-1)//2
        d = b//2
        a = b-d
        z = [0]*(n+1)
        for j in range(d+1):
            i = a+j
            c = (-1)**(d-j)*comb(d,j)*(i*(i+1)//2)**(2*s)
            z[2*i+2] += c
            z[i+1] -= c
            z[2*i] -= c
            z[i] += c
        assert sum(z)==0
        for r in range(1,s+1):
            assert sum(F(z[i],i**(2*r)) for i in range(1,n+1) if z[i])==0
        exact = sum(v*x for v,x in zip(h,z))
        assert exact == F((-1)**d,2**(6*s)*q)*prod(F(2*j,q-2*j) for j in range(1,d+1))
        def mod(x):
            return x.numerator*pow(x.denominator,-1,p)%p
        digit = -mod(q*value)*pow(mod(q*exact),-1,p)%p
        value += (digit if digit <= p//2 else digit-p)*exact
        assert (2**n*lcm(*range(1,q))*value).denominator==1
        assert value.denominator%q
        changed += digit!=0
        higher += q>p
    assert (2**n*lcm(*range(1,threshold+1))*value).denominator==1
    return len(powers),changed,higher


if __name__ == '__main__':
    print('layers, nonzero digits, higher powers', *map(sum,zip(*(check(n,s) for n in (256,512,1024) for s in (2,4,7)))))
