"""Check exact reduced fractions and the contour formula at finite order."""
from math import factorial
from fractions import Fraction
import mpmath as mp
from check_gamma_mellin_logradius import val


def values(a,b,indices):
    f=[0]
    row=[1]
    fact=[1]
    for n in range(1,max(indices)+1):
        fact.append(n*fact[-1])
        v=0
        if n%2==0:
            k=n//2
            v+=(1+n)*(6*b-2*a*k)*(-1)**k*(fact[n]//fact[k])
        if n%3==0:
            k=n//3
            v-=(1+n)*6*b*(-1)**k*(fact[n]//fact[k])
        assert v%n==0
        f.append(v//n)
        row=[n*row[0]]+[row[i-1]+n*row[i] for i in range(1,n)]+[1]
        if n in indices:
            yield n,Fraction(sum(i*j for i,j in zip(row,f)),fact[n])


def check(a,b):
    indices={2*p**(r+1):(p,r) for p in (5,7,11,13,17,19) for r in (1,2)
             if 2*p**(r+1)<800 and b%p}
    for n,s in values(a,b,indices):
        p,r=indices[n]
        assert val(s.denominator,p)==2*p**r+(p**r-1)//(p-1)+r
    print(a,b,len(indices))


if __name__=="__main__":
    for args in [(0,1),(1,2),(3,5)]:
        check(*args)
def normalized(w,a=0,b=1):
    # Local integral, with the exact limiting phase stationary to rounding error.
    n = mp.nint(2*w*mp.exp(w))-1
    B = 2*a*w*w if a else 6*b
    def integrand(v):
        y = w + v/mp.sqrt(w)
        t = y+1j*mp.pi
        z = t*t
        corr = 2*a*z+6*b-a-3*b*mp.exp(z)*mp.e1(z)
        corr += b*(2*mp.e1(z*t)-6*mp.exp(-z*t))*mp.exp(z)
        amp = mp.exp((w-y)*(w+y)+2*w-(n+1)*mp.log1p(mp.exp(-y)))
        return -mp.im(corr*mp.exp(-2j*mp.pi*y))*amp/(B*mp.sqrt(mp.pi))
    return mp.quad(integrand,[-9,-4,0,4,9])


if __name__=="__main__":
    mp.mp.dps = 35
    for size in (100,1000,10000):
        for side in [1,-1]:
            s = normalized(mp.mpf(size)+side*mp.mpf('0.25'))
            print(size,side,mp.nstr(s,9))
            assert abs(side-s)<12/size
