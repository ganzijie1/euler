from fractions import Fraction as Q
from math import gcd

def last(z,B):
    p,a,q,b=0,1,1,0
    u,v=z.numerator,z.denominator
    while v:
        t,w=divmod(u,v)
        if q+t*b>B:
            break
        p,a,q,b=a,p+t*a,b,q+t*b
        u,v=v,w
    return Q(a,b)

def bounded(lo,hi,B):
    a=last(lo,B)
    assert a==last(hi,B)
    assert max(abs(lo-a),abs(hi-a))*a.denominator*B<1
    return a

def first(lo,hi,X):
    p,a,q,b=0,1,1,0
    u,v=lo.numerator,lo.denominator
    u2,v2=hi.numerator,hi.denominator
    while v and v2:
        t,w=divmod(u,v)
        t2,w2=divmod(u2,v2)
        assert t==t2
        p,a,q,b=a,p+t*a,b,q+t*b
        f=Q(a,b)
        if max(abs(lo-f),abs(hi-f))*X**6<1:
            return f
        assert (lo-f)*X**6>=1 or (f-hi)*X**6>=1
        u,v,u2,v2=v,w,v2,w2
    raise ArithmeticError

loglo=sum(Q(2,(2*i+1)*3**(2*i+1)) for i in range(90))
loghi=loglo+Q(9,4*3**181)
h=Q(0)
for i in range(1,2**14+1):
    h+=Q(1,i)
    if i<256 or i&(i-1):
        continue
    X=i
    k=X.bit_length()-1
    g=h-Q(1,2*X)
    D=6*(10*X*X+1)
    R=Q(5,D)
    a=bounded(g-k*loghi,g-k*loglo,X**3)
    q=a.denominator
    b2=Q(1,12*X**2)-Q(1,120*X**4)
    b3=b2+Q(1,252*X**6)
    z=Q(4,7)
    control=bounded(z-b3,z-b2,X**3)
    assert control==z-R
    assert first(z-b3,z-b2-Q(1,252*X**6)+Q(1,240*X**8),X)==z-R
    f=first(g-k*loghi,g-k*loglo,X)
    print(k,q,gcd(q,D),q//gcd(q,D),control.denominator//gcd(control.denominator,D),
          f.denominator//gcd(f.denominator,D))
