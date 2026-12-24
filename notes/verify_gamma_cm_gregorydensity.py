"""Compare both moment formulas by exact truncation, then check S independently."""
from fractions import Fraction as F
from math import comb
from mpmath import mp
mp.dps=55


def check(N):
    # C(X)=1-2X+X^3, with L and the coefficient of log 2 both zero.
    c=[1,-2,0,1]
    u=[]
    for i in range(N+8):
        z=sum((-1)**i*comb(j,i)*v for j,v in enumerate(c))
        u.append(F(z)-sum(u[h]/(i-h+1) for h in range(i)))
    for j in range(8):
        for t in (F(1,7),F(3,5),F(17,19)):
            # Original finite geometric series and the swapped integral at fixed t.
            a=t**j*sum(t**l/(N+j+l) for l in range(31))
            b=t**(-N)*sum(t**(N+j+l)/(N+j+l) for l in range(31))
            assert a==b
        s=sum(u[h]/h for h in range(1,N+j))
        def integrand(t):
            if t==0 or t==1:
                return mp.zero
            z=1-1/t
            H=t**(N-2)*(1-2*z+z**3)
            return H*t**j/(mp.log((1-t)/t)**2+mp.pi**2)*mp.hyp2f1(1,N+j,N+j+1,t)/(N+j)
        error=abs(mp.quad(integrand,[0,mp.mpf('0.5'),1])-mp.mpf(s.numerator)/s.denominator)
        assert error<mp.mpf('1e-43'),error
    print(N,'ok',flush=True)


if __name__=='__main__':
    for N in (6,11):
        check(N)
