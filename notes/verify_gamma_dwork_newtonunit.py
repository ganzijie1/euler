from math import comb,prod,factorial
from fractions import Fraction
import mpmath as m
def val(n,p):
    assert n
    a=0
    while n%p==0:
        n//=p
        a+=1
    return a
def ilog(n,p):
    a=0
    while n>=p:
        n//=p
        a+=1
    return a
def test(p,N):
    a=ilog(N,p)
    d=p**a*(1+(p-1)*p**(3*N))
    B=[prod(p*j+r for r in range(1,p)) for j in range(N)]
    T=-m.log(B[0])
    S=0
    for n in range(2,N+1):
        w=n-1
        v=w-ilog(w,p)+val(factorial(w),p)
        mod=p**v
        R=prod(pow(B[j],(-1)**(j+1)*comb(w,j),mod) for j in range(n))%mod
        assert R==1
        M=p**(a+N)
        b=val(n,p)
        r=(d//p**b)*pow(n//p**b,-1,M)%M
        y=r+M*round(Fraction(d-n*r,n*M))
        assert (y*n-d)%(M*p**b)==0 and 2*abs(y*n-d)<=n*M
        z=sum((-1)**(j+1)*comb(w,j)*m.log(B[j]) for j in range(n))
        assert z>0
        T+=z/n
        S+=z*(m.mpf(y)/d-1/m.mpf(n))
    tail=(p-1)*m.euler+m.log(p)-T
    def rem(t):
        q=-m.expm1(-p*t)
        return sum(m.exp(-r*t) for r in range(1,p))*(p*t/q-sum(q**(n-1)/n for n in range(1,N+1)))/t
    I=m.quad(rem,[0,1,m.inf])
    assert tail>0 and abs(tail-I)<m.mpf('1e-48') and abs(S)<p**(-N)
    return m.nstr(tail,8)
if __name__=='__main__':
    m.mp.dps=95
    for p in (5,7,11,13,17):
        print(p,test(p,36))
