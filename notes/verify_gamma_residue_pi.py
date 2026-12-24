"""Check Taylor denominators and interpolation of the pi-squared coefficients."""
from fractions import Fraction as Q
from math import lcm,comb,factorial
from sympy import Matrix


def check_denominators(limit):
    a=Q(0)
    d=1
    for n in range(1,limit+1):
        a=(a+Q(1,n))/2
        d=lcm(d,n+1)
        assert d%a.denominator==0


def coefficient(m,r,j,k):
    # Coefficient of (x+1)^r in x^(m+j+k)*(1-x)^m.
    u=m+j+k
    return sum(comb(u,i)*(-1)**(u-i)*comb(m,r-i)*2**(m-r+i)*(-1)**(r-i)
               for i in range(r+1))


def check_moments(n):
    r=n-1
    m=r+4
    a=Matrix(n,n,lambda j,k:coefficient(m,r,j,k))*((-1)**r*factorial(r))/12
    v=Matrix(list(range(1,n+1)))
    b=a.inv()*v
    # Direct polynomial expansion in x and differentiation at -1.
    for j in range(n):
        value=0
        for k in range(n):
            for i in range(m+1):
                h=m+j+k+i
                value+=b[k]*comb(m,i)*(-1)**(i+h)*comb(h,r)*factorial(r)/12
        assert value==j+1


if __name__=='__main__':
    check_denominators(3000)
    for n in range(1,17):
        check_moments(n)
    print('3000 denominators, 16 moment systems passed')
