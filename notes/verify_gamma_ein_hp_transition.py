"""Check exact forward relations, divisibility, and transport for rational inputs."""
from math import gcd, lcm
from fractions import Fraction as F

def check(c,nmax):
    p0,p=F(0),F(1)
    q0,q=1,2
    H=F(1)
    D=(2*H-c).denominator
    rises=falls=flat=0
    for m in range(2,nmax+1):
        u=p-c*q
        v=(m-1)**2*(p0-c*q0)+1
        p0,p=p,2*m*p-(m-1)**2*p0-F(m-2,m)
        q0,q=q,2*m*q-(m-1)**2*q0
        U=p-c*q
        V=m*m*(p0-c*q0)+1
        H+=F(1,m)
        d=(2*H-c).denominator
        assert d==lcm(U.denominator,V.denominator)
        assert m*d%D==0 and m*D%d==0
        assert u==(V-1)/m**2 and v==2*V/m-U
        rises+=d>D
        falls+=d<D
        flat+=d==D
        # Projected relation lattices satisfy one congruence.
        for x,y in [(D,0),(0,D),(int(D*v),-int(D*u))]:
            z=-x*u-y*v
            assert z.denominator==1
            r,s,t=-m*m*y,x+2*m*y,m*m*z-x
            assert r*U+s*V+t==0
            for X,Y in [(d,0),(0,d),(int(d*V),-int(d*U))]:
                Z=-X*U-Y*V
                assert Z.denominator==1
                delta=r*Y-s*X
                assert delta%d==0
                assert delta*U==s*Z-t*Y
        D=d
    print(c, "rises", rises,"falls", falls,"flat", flat)

for candidate in (F(0),F(1,2),F(7,11),F(577,1000)):
    check(candidate,250)
