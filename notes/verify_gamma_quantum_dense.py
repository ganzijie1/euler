"""Integer checks of dense twofold interpolation."""
from math import comb, factorial
from flint import fmpq, arb, ctx

def approx(n):
    weights = [0]+[(-1)**(n-i)*comb(2*n,n-i)*i**(2*n) for i in range(1,n+1)]
    fact = factorial(2*n)
    assert sum(weights)*2 == fact
    h = [fmpq(0)]
    s = fmpq(0)
    for j in range(1,n*n+1):
        s += fmpq(1,j)
        h.append(s-fmpq(1,2*j))
    a = sum(weights[i]*h[i] for i in range(1,n+1))
    b = sum(weights[i]*weights[j]*h[i*j] for i in range(1,n+1) for j in range(1,n+1))
    return 4*(fact*a-b)/fact**2


def val(n,p):
    assert n != 0
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a


if __name__ == '__main__':
    ctx.prec = 1000
    for p in (2,3,5,7,11,13):
        m=1
        while p**m<=130:
            n=p**m+1
            if n>=5:
                s=approx(n)
                assert val(s.p,p)-val(s.q,p)==2*val(2,p)-2*val(factorial(2*n),p)-2*m
                err=arb.const_euler()-arb(s)
                assert err>0
                print(n,p,float(-err.log()/n),float(arb(s.q).log()/n**2))
            m+=1
