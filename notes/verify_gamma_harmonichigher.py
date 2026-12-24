from fractions import Fraction as F
from math import comb
from verify_gamma_harmonicpoles import vp,detval


def terms(t,d):
    for i in range(d+1):
        x=t+i
        c=(-1)**i*comb(d,i)
        yield x,c*(2*x-1)
        yield 2*x,-2*c*(4*x-1)


def R(x,a,l):
    return F(1,(x-1+a)**l)-F(1,(x+a)**l)-F(1,(2*x-2+a)**l)+F(1,(2*x+a)**l)


def T(x,l):
    return F(1,(2*x-1)**l)+F(1, (2*x)**l)-F(1,x**l)


def test(q,m,A=1,L=2):
    d=L+4
    idx=[(a,l) for a in range(A,-1,-1) for l in range(1,L+1)]+[(-1,l) for l in range(2,L+1)]
    cols=[]
    diag=[]
    for a,b in idx:
        xi=1 if a==0 else -d-max(a,0)
        t=q*b+1
        weights=list(terms(xi+q**m*t,d))
        assert sum(c*T(x,1) for x,c in weights)==0
        cols.append([q**(m*l)*sum(c*(R(x,h,l) if h>=0 else T(x,l)) for x,c in weights) for h,l in idx])
        def coeff(l):
            if a>0:
                return (-1)**d*(2*a+1)
            if a==0:
                return 1-F(1,2**l)
            return (-1)**d*(F(1,2**l)-1)*(F(2,2**l)-1)
        diag.append([F(coeff(l),t**l) if a==h else F(0) for h,l in idx])
    assert detval(cols,q)==detval(diag,q)


if __name__=='__main__':
    for p in [2,3,5,7]:
        test(p,25)
        test(p,25,0,3)
        print(p,'ok',flush=True)
