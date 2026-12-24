from math import comb
from flint import fmpq as Q, fmpq_mat as Mat, arb, ctx


def bounds(k):
    n=2*k+1
    h=[Q(1)]
    for i in range(1,n):
        h.append(-sum(h[j]/(i-j+1) for j in range(i)))
    m=[Q(1),Q(0)]+[sum((-1)**(j+1)*comb(i,j)*h[j+1]/(j+1)
                        for j in range(i+1)) for i in range(n-1)]
    assert m[2]==Q(1,2) and m[3]==Q(11,24)
    def cost(shift):
        b=Mat([[shift(i)] for i in range(1,k+1)])
        a=Mat([[shift(i+j) for j in range(1,k+1)] for i in range(1,k+1)])
        y=a.solve(b)
        assert a*y==b
        unit=Mat([[int(i==0)] for i in range(k)])
        return (b.transpose()*y)[0,0],y[0,0],a.solve(unit)[0,0]
    lo=cost(lambda j:m[j+1])[0]
    c,h0,a=cost(lambda j:m[j]-m[j+1])
    b=1+2*h0
    disc=b*b+4*a*(1-c)
    hi=(-arb(b)+arb(disc).sqrt())/(2*a)
    assert (-arb(b)-arb(disc).sqrt())/(2*a)<arb(lo)
    return lo,hi


if __name__=='__main__':
    ctx.prec=120
    gamma=arb.const_euler()
    for k in [1,2,4,8,16,32,64]:
        lo,hi=bounds(k)
        n=2*k+1
        ell=arb(n+2).log()
        assert arb(lo)<gamma<arb(hi)
        print(n,arb(lo).str(14),arb(hi).str(14),
              ((gamma-arb(lo))*n**2*ell**2).str(7),
              ((arb(hi)-gamma)*n**2*ell*ell.sqrt()).str(7),flush=True)
