from math import comb, gcd, lcm
from fractions import Fraction as F
from sympy import primerange


def tails(n):
    s = [0]*(n+2)
    for i in range(n,-1,-1):
        s[i] = s[i+1]+comb(n,i)
    return s


def check(nmax):
    sums = [tails(n) for n in range(nmax+1)]
    count = 0
    for n in range(2,nmax+1):
        for a in range(1,n):
            c = comb(n,a)
            m = 1
            for k in range(1,n-a+1):
                m = lcm(m,k)
                f = sum(F(comb(n-a,j),comb(a+j,j)) for j in range(k))
                g = sum(F(2**(j-1)*a*comb(n-a,j-1),j*comb(n,j)) for j in range(1,k+1))
                assert c*f == sums[n][a]-sums[n][a+k]
                assert c*g == sums[n][a]-2**k*sums[n-k][a]
                assert comb(a+k,k)*m % f.denominator == 0
                assert comb(n,k)*m*m % g.denominator == 0
                count += 1
    print(count)


def bound(d,h):
    s,t = tails(2*d),tails(h)
    multiple = 1
    for q in primerange(d+1,h+1):
        multiple = lcm(multiple,s[q]//gcd(s[q],t[q]<<(2*d-h)))
    return multiple.bit_length()-1


if __name__ == '__main__':
    check(40)
    for d in (50,100,200,400,800):
        print(d,[bound(d,h) for h in (5*d//4,3*d//2,2*d-1,2*d)])
