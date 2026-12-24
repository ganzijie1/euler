from fractions import Fraction as F
from math import comb, factorial, log

def values(N,d=2):
    h=[F(0)]
    for j in range(1,d*N+1):
        h.append(h[-1]+F(1,j))
    coeff=[1]
    C=F(0)
    value=F(1)
    for n in range(1,N+1):
        g=sum((-1)**(n-j)*comb(n,j)*j**(n-1)*(h[d*j]-h[j]) for j in range(1,n+1))/factorial(n-1)
        if n>1:
            value-=C*g
        coeff=[x-n*y for x,y in zip(coeff+[0],[0]+coeff)]
        C=-sum(F(coeff[r]*d**r,d**r-1) for r in range(1,n+1))
        yield n,value,C,g

if __name__=='__main__':
    import mpmath as mp
    mp.mp.dps=120
    for n,v,c,g in values(100):
        if n%10==0:
            err=mp.mpf(v.numerator)/v.denominator-mp.euler
            print(n,mp.nstr(err,6),round(float(c),4),round(log(v.denominator)/n**2,4),round(log(c.denominator)/n**2,4))
