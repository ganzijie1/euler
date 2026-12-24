from fractions import Fraction as F
from math import factorial
import mpmath as mp


def v2(x):
    return (x & -x).bit_length()-1


def h(n):
    return sum(F(1,i) for i in range(1,n+1))-F(1,2*n)


def interpolant(n):
    # All points have the form 1/i**2.
    prod = [1]
    for i in range(1,n+1):
        prod = [a-i*i*b for a,b in zip(prod+[0],[0]+prod)]
    r = [F(0)]*n
    for i in range(1,n+1):
        c = F(2*(-1)**(n-i)*i**(2*n),factorial(n-i)*factorial(n+i))*(h(2*i)-h(i))
        v = 0
        for j in range(n):
            v = prod[j]+v*i*i
            r[j] += c*v
    return r


def value(r,l):
    return h(2**l)-l*r[0]+sum(r[k]*F(4**k,4**k-1)/4**(l*k) for k in range(1,len(r)))


if __name__=='__main__':
    mp.mp.dps=300
    for n in list(range(2,35))+[65,129]:
        r = interpolant(n)
        m = n.bit_length()
        a = value(r,0)
        assert all(value(r,k)==a for k in range(1,m+1))
        assert mp.mpf(a.numerator)/a.denominator < mp.euler
        if n==2**(m-1)+1 and n>=5:
            for k in range(m+1,m+4):
                s=value(r,k)
                assert v2(s.denominator)==2*(k-1)*(n-1)+m+1
        print(n, v2(a.denominator), a.denominator.bit_length())
