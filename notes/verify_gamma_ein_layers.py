"""Prime layers of six-term lcms by exact arithmetic."""
from verify_gamma_ein_branch import values
from fractions import Fraction
from math import factorial, lcm
from sympy import primerange


def val(n,p):
    assert n
    t=0
    while n%p==0:
        n//=p
        t+=1
    return t


def test(r,N):
    a=values(N,r)
    tests={}
    H=[Fraction(0)]
    for j in range(1,32):
        H.append(H[-1]+Fraction(1,j))
    for n in range(15,N+1):
        det=n*(64*n**5-16*n**4+144*n**3-194*n**2+491*n-162)
        D=lcm(*(x.denominator for x in a[n-5:n+1]))
        M=(2**n*factorial(2*n))//factorial(n)
        for p in primerange(11,2*n+1):
            k,h=divmod(2*n,p)
            if p*p<=2*n or h<10 or det*r.denominator%p==0:
                continue
            if (H[k]+(0 if k%2 else Fraction(1,k))).numerator%p==0:
                continue
            assert val(D,p)-val(M,p)==2-k%2,(r,n,p,k,h)
            tests[k]=tests.get(k,0)+1
    return tests


if __name__=='__main__':
    for r in (Fraction(0),Fraction(1,2),Fraction(7,13)):
        t=test(r,240)
        print(r,sum(t.values()),t)
