"""Scan rational approximations of an actual positive Gamma product via intervals."""
from math import lcm,comb
from flint import arb,ctx
from sys import argv

def scan(N):
    L=lcm(*range(1,N+1))
    M=L*L
    n=N//2
    lower=L**(2*N//5)
    upper=L**((3*N+4)//5)
    bits=2*upper.bit_length()+10*N+180
    with ctx.workprec(bits):
        g=arb(0)
        for j in range(1,N+1):
            term=(1+arb(j)/M).lgamma()
            g+=((-1)**(j-1)*comb(N,j)*(M//j))*term
        y=(-g/L).exp()
        assert y>1 and y<2
        x=y
        p0,p1=0,1
        q0,q1=1,0
        count=0
        best=arb(1)
        while True:
            a=x.floor().unique_fmpz()
            assert a is not None,N
            p0,p1=p1,a*p1+p0
            q0,q1=q1,a*q1+q0
            if q1>upper:
                break
            if q1>=lower:
                err=abs(q1*y-p1)*q1
                assert err*n*L>4,(N,err)
                count+=1
                best=min(best,err)
            x=1/(x-a)
        assert n*L>8
        return count,best

if __name__=='__main__':
    for N in map(int,argv[1:]):
        count,best=scan(N)
        print(N,count,best.str(10),flush=True)

