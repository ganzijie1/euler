from flint import arb,ctx,fmpq as Q
from math import comb,lcm


def test(n):
    M=n//2
    L=2*lcm(*range(1,2*M+2))
    H=sum(Q(1,k) for k in range(1,n+1))-Q(1,2*n)
    R=arb.const_euler()+arb(n).log()-H
    for m in range(1,M+2):
        v=Q(1,2*m*(2*m+1)*comb(2*m,m))
        if m<=M:
            assert (v*L).q==1
        lam=(-1)**(m-1)*sum((-1)**j*comb(2*m,m+j)*arb(Q(n*n-j*j,n*n)).log()
                 for j in range(1,m+1))
        assert lam>0
        if m<=M:
            R-=(-1)**(m-1)*v*lam
            assert (-1)**m*R>0
        else:
            assert abs(R)<v*lam
    print(n,round(float((abs(R)*L).log()/n),5),flush=True)


if __name__=='__main__':
    ctx.prec=2400
    for n in [10,20,40,80,160,320]:
        test(n)
