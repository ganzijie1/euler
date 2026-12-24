from math import isqrt, lcm
from fractions import Fraction
from flint import fmpq, fmpz_mat


def check(n):
    d=n-1
    w=2*d+((3*d+1)|1)+3
    h=w-n
    L=lcm(*range(1,d+w+1))
    p,q=[fmpq(0),fmpq(1)],[1,2]
    for j in range(1,d+w):
        p.append(2*(j+1)*p[-1]-j*j*p[-2]-1+fmpq(2,j+1))
        q.append(2*(j+1)*q[-1]-j*j*q[-2])
    c=Fraction(int(p[h].p),int(p[h].q)*q[h]).limit_denominator(1<<isqrt(9*n))
    def data(a,b):
        v=[int(L*(b*x-a*y)) for x,y in zip(p,q)]
        mat=fmpz_mat([[v[i+j] for j in range(w)] for i in range(n)])
        span=mat.transpose().hnf()
        g=int(abs(fmpz_mat([[span[i,j] for j in range(n)] for i in range(n)]).det()))
        det=abs(int(fmpz_mat([[v[h+i+j] for j in range(n)] for i in range(n)]).det()))
        assert det%g==0
        return g,det//g
    g0,t0=data(0,1)
    g,t=data(c.numerator,c.denominator)
    assert g0*(2*c.denominator)**n%g==0 and g*2**n%g0==0
    k=isqrt(169*n**3)//2
    print(n,c,t.bit_length()-t0.bit_length(),k,(t<<k)>t0,flush=True)


if __name__=='__main__':
    for n in (4,8,12,16,20,24,28,32):
        check(n)
