from math import lcm
from flint import fmpz, fmpq


def ratio(x):
    d=fmpz(lcm(*range(1,4*x+1)))
    A=B=H=fmpz(0)
    A=t=fmpz(1)
    for n in range(1,4*x+1):
        H+=d//n
        t*=x**3
        A=n**3*A+t
        B=n**3*B+t*H
    return fmpq(B,A*d)


def hit(c,x):
    u,v=c.p,c.q
    p0,p1,q0,q1=0,1,1,0
    while v:
        t,w=divmod(u,v)
        p,q=t*p1+p0,t*q1+q0
        if q>1<<(6*x):
            break
        p0,p1,q0,q1=p1,p,q1,q
        u,v=v,w
    err=abs(c.p*q1-c.q*p1)
    assert q1>0 and q1<=1<<(6*x)
    assert (err<<(7*x))<q1*c.q
    assert (err<<(6*x))<c.q
    print(x,q1.bit_length(),int(p1%1000000007),int(q1%1000000007),
          (q1*c.q).bit_length()-err.bit_length(),flush=True)


if __name__=="__main__":
    r=ratio(4)
    for ell in range(2,11):
        x=2**ell
        double=ratio(2*x)
        hit((ell+1)*r-ell*double,x)
        r=double
