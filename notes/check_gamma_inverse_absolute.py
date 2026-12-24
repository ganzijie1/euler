from fractions import Fraction as F
from math import comb, gcd, lcm
from sympy import primerange


def verify(n,d,t):
    D = t//4
    assert D>d
    h = [F()]
    for i in range(1,n+1):
        h.append(h[-1]+F(1,i))
    h = [F()]+[h[i]-F(1,2*i) for i in range(1,n+1)]
    powers = {}
    for p in primerange(3,n):
        q = p
        while q<n:
            if q>t:
                powers[q]=p
            q *= p
    value=sum(h)
    for q,p in sorted(powers.items(),reverse=True):
        b=(q+1)//2
        coeff=[(-1)**j*comb(D,j)*(b-j)**d for j in range(D+1)]
        assert sum(coeff)==0
        for r in range(1,d+1):
            assert not sum(F(x,(b-j)**r) for j,x in enumerate(coeff))
        a=sum(x*(h[2*(b-j)]-h[b-j]) for j,x in enumerate(coeff))
        def mod(x):
            return x.numerator*pow(x.denominator,-1,p)%p
        assert mod(a*q)==pow(b,d,p)
        value-=a*(mod(q*value)*pow(mod(q*a),-1,p)%p)
        assert value.denominator%q
    assert (2**n*lcm(*range(1,t+1))*value).denominator==1
    return len(powers)


if __name__=='__main__':
    print(sum(verify(n,d,t) for n in (256,512,1024) for d,t in ((4,32),(8,84),(12,180))), 'layers passed')
