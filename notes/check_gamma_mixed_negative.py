from fractions import Fraction as F
from math import comb, factorial


def check(count):
    h = [F(0)]
    h2 = [F(0)]
    old = (0,0,0,1)
    for n in range(1, count+1):
        h.append(h[-1]+F(1,n))
        h2.append(h2[-1]+F(1,n*n))
        x,y = 2*h[n]**2+h2[n],2*h[n]
        p,q = 2*h[n],1
        for j in range(1,n+1):
            w = comb(n,j)**2*factorial(j)
            t = 2*h[n-j]-h[j]
            x += F(w,j)*(t-F(1,j))
            y += F(w,j)
            p += w*t
            q += w
        a,b,c,d = old
        assert x-a == 2*p/n-c-F(1,n*n)
        assert y-b == F(2*q,n)-d
        den = (x/y).denominator
        for prime in range(2,n+1):
            if any(prime%i==0 for i in range(2,int(prime**0.5)+1)):
                continue
            power = prime
            while power*prime<=n:
                power *= prime
            k = n//power
            if (2*h[k]**2+h2[k]).numerator%prime:
                assert den%power == 0
                if 2*h[k].numerator%prime:
                    assert den%(power*prime) != 0
        old = (x,y,p,q)
    print('verified through',count)


if __name__ == '__main__':
    check(128)
