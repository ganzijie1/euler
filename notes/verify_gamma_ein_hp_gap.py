"""Test HP adjacent transport, residues and integral coordinates."""
from fractions import Fraction as F
from math import factorial, lcm
from mpmath import mp

def tail(n):
    v=mp.mpf(1)/(n+1)**2
    out=v
    for j in range(1,500):
        v *= -mp.mpf(j)/(n+1+j)**2
        out += v
        if abs(v)<mp.eps:
            break
    return out

def check():
    mp.dps=300
    def real(x):
        return mp.mpf(x.numerator)/x.denominator
    G=mp.e*mp.e1(1)
    Q,S,P,H=[1,2],[0,1],[F(0),F(1)],[F(0),F(1)]
    worst=0
    for n in range(2,101):
        for seq in (Q,S,P):
            seq.append(2*n*seq[-1]-(n-1)**2*seq[-2])
        P[-1]-=F(n-2,n)
        H.append(H[-1]+F(1,n))
        assert S[n]*Q[n-1]-S[n-1]*Q[n]==factorial(n-1)**2
        u=real(P[n])-mp.euler*Q[n]
        err=abs(Q[n]*G-S[n]-mp.e*(u+tail(n)))
        worst=max(err,worst)
        for c in (F(2,3),F(7,11)):
            U=P[n]-c*Q[n]
            V=n*n*(P[n-1]-c*Q[n-1])+1
            assert lcm(U.denominator,V.denominator)==(2*H[n]-c).denominator
            x,y=3*n-1,5-n
            z=-x*U-y*V
            u0=P[n-1]-c*Q[n-1]
            v0=(n-1)**2*(P[n-2]-c*Q[n-2])+1
            xp,yp=2*n*x+n*n*y,-x
            assert xp*u0+yp*v0+z+F(2*x,n)+y==0
            for Z in (Q,S):
                assert xp*Z[n-1]+yp*(n-1)**2*Z[n-2]==x*Z[n]+y*n*n*Z[n-1]
    assert worst<mp.mpf('1e-135')
    print("Maximum absolute residue identity error",mp.nstr(worst,5))

if __name__=='__main__':
    check()
