"""Check adjacent determinants against definitions and their common divisor."""
from math import comb, factorial, gcd
from fractions import Fraction as F


def direct(a,b):
    def h(n):
        return sum((F(1,j) for j in range(1,n+1)),F())
    def row(d):
        v = [F(comb(d,j)*b**j,factorial(j-1)) for j in range(1,d+1)]
        t = 1+sum(z*(h(d-j)-2*h(j)+F(1,j)) for j,z in enumerate(v,1))
        return sum(v), t
    x,y = row(a)
    z,w = row(a+1)
    return factorial(a)*factorial(a+1)*(x*w-y*z)


def sequence(b,n):
    prev,cur = 0,b
    det = -b
    for a in range(1,n+1):
        det = a*(a+1)*det+cur*b**a*(a*a+(1-2*b)*a-b)
        if a <= 20:
            assert det == direct(a,b)
        yield det
        prev,cur = cur,(2*a+b)*cur-a*(a-1)*prev


if __name__ == "__main__":
    n = 1500
    for a,values in enumerate(zip(*(sequence(b,n) for b in (1,2,4))),1):
        assert gcd(*values)==1, (a,gcd(*values))
    print(n, "unit gcd cases and 60 determinant checks")
