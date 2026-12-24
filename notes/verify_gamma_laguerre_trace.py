from math import comb, factorial, log
from fractions import Fraction as F
import mpmath as mp

def trace(n,m):
    poly=[(-1)**j*comb(n+m,j)*factorial(n)//factorial(n-j) for j in range(n+1)]
    s=[n]
    r=n*sum((F(1,j) for j in range(1,m+1)),F(0))
    for k in range(1,n):
        s.append(-k*poly[k]-sum(poly[j]*s[k-j] for j in range(1,k)))
        num=sum((-1)**j*comb(m+k,k-j)*s[j]*(factorial(k)//factorial(j)) for j in range(k+1))
        r-=F(num,k*factorial(k)*comb(m+k,k))
    return r

if __name__=='__main__':
    mp.mp.dps=200
    for n in (20,40,80):
        for m in (n,2*n,4*n,8*n,16*n,32*n):
            r=trace(n,m)
            e=mp.loggamma(n+m+1)-mp.loggamma(m+1)+n*mp.euler-mp.mpf(r.numerator)/r.denominator
            print(n,m,round(float(mp.log(abs(e))/n),4),round(log(r.denominator)/n,4))
