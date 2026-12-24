from fractions import Fraction as F
from sympy import Matrix, bernoulli
from flint import arb,ctx


def ball(x):
    return arb(int(x.numerator))/int(x.denominator)


def check(k):
    m=2**k
    x=m*m
    moments=[F((k*4**j-k+1)*abs(bernoulli(2*j))/(2*j)) for j in range(1,24)]
    full=sum(F(1,j) for j in range(1,m+1))
    half=sum(F(1,j) for j in range(1,m//2+1))
    value=arb.const_euler()-ball(k*half-(k-1)*full-F(k+1,2*m))
    assert value>0
    last=F(0)
    for d in range(1,11):
        matrix=Matrix(d,d,lambda i,j:moments[i+j])
        assert matrix.det()>0
        p=[F(t) for t in matrix.inv()*Matrix([-moments[i+d] for i in range(d)])]+[F(1)]
        q=sum(t*(-x)**i for i,t in enumerate(p))
        numerator=-sum(p[i]*(-x)**j*moments[i-j-1] for i in range(1,d+1) for j in range(i))
        assert q!=0 and numerator/q>last
        last=numerator/q
        norm=sum(p[i]*moments[d+i] for i in range(d+1))
        assert norm>0
        assert value>ball(last) and value<ball(last+norm/(x*q*q))
    print(k,'10 exact recurrences and interval bounds passed')


if __name__=='__main__':
    ctx.prec=1600
    for k in (2,3,4,6,8,10,12,14):
        check(k)
