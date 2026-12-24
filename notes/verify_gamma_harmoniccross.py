from math import comb,prod
from fractions import Fraction as F
from verify_gamma_harmonicpoles import vp


def test(q,other,g=3,h=6,H=18):
    labels=[2,other,2*other]
    def A(j):
        return prod(g*j+a for a in range(1,g+1))
    for v in labels:
        den=g*v*v
        j=(q**H-1)*pow(den,-1,q**(H+1))%q**(H+1)
        w=vp(A(F(-1,den)),q)
        assert w==vp(A(j),q)
        def harmonic_increment(d,t):
            result=0
            order=H-w+vp(A(t),q)
            for a in range(1,d+1):
                z=d*t+a
                if z%q**order==0:
                    z1=z//q**order
                    assert z1%q
                    result+=pow(z1,-1,q)*(A(t)//q**vp(A(t),q))
            return result
        def row(b,t):
            return harmonic_increment(g*b,t)-harmonic_increment(b,t)
        for u in labels:
            c=2*q if u==2 else 2
            def term(i):
                t=j+i
                return (-1)**i*comb(h,i)*(c*row(u,t)-row(u*u,t))
            z=sum(term(i) for i in range(h+1))%q
            if u<v:
                assert z==0
            if u==v:
                assert z!=0
        print(q,v,w)


if __name__=='__main__':
    for q,t in [(31,37),(37,31),(43,47),(47,43)]:
        test(q,t)
