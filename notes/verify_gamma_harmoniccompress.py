from fractions import Fraction as F
from math import comb,prod,gcd,lcm,factorial
from verify_gamma_harmonicpoles import vp

factors=[(1,1),(3,1),(3,2),(6,1),(6,5),(4,1),(4,3)]+[(12,i) for i in range(1,12,2)]


def A(j):
    return prod(a*j+b for a,b in factors)


def W(j):
    def H(g):
        return sum(F(1,g*j+k) for k in range(1,g+1))
    t,u,v=[H(3*b)-H(b) for b in (1,2,4)]
    return t,-3*t+8*u-4*v


def check(N):
    c=-4*A(F(-1,2))
    assert c.denominator==1
    s=int(N**0.5)
    h=s+len(factors)
    e=h+vp(factorial(h),2)+vp(c,2)
    D=lcm(*range(1,4*N+1,2))
    n=0
    d=1
    for i in range(N,110*N-h+1):
        val=c*2**h*factorial(h)/prod(2*i+2*j+1 for j in range(h+1))
        if i<=N+4:
            y=z=0
            for k in range(h+1):
                t,v=W(i+k)
                u=(-1)**k*comb(h,k)*A(i+k)
                y+=t*u
                z+=v*u
            assert y==0 and z==val
        n=gcd(n,val.numerator)
        d=lcm(d,val.denominator)
    assert vp(F(n,d),2)==e
    assert (F(2**e,D)/F(n,d)).denominator==1
    print(N,e,'passed')


if __name__=='__main__':
    for N in [64,128,256,512]:
        check(N)
