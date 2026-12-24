from flint import arb, ctx, fmpq as Q
from math import log


def check(b,j,h):
    m=b**j
    n=b**(j+h)
    limit=m+n+2
    inv=[Q(1)]
    for i in range(1,limit+1):
        inv.append(-sum(inv[i-k]/(k+1) for k in range(1,i+1)))
    ctx.prec=3*limit+120
    values={}
    for k in range(1,n+1):
        if k in (m,n):
            partial=Q(0)
            for i in range(1,limit+1):
                partial-=inv[i]/i
                if i>=limit-5:
                    values[k,i]=partial
        inv=[Q(1)]+[inv[i]-inv[i-1] for i in range(1,limit+1)]
    for s in range(-3,3):
        N=m+n+s
        R=((j+h)*values[m,N]-j*values[n,N])/h
        err=arb.const_euler()-R
        lead=arb.const_euler()+arb(m).log()-values[m,N]
        assert (err/lead>0 if s>=-2 else err/lead<0)
        if s==-2:
            print(m,n,(err/lead).str(8),round(log(int(R.q))/(N*log(N)),4),flush=True)


if __name__=='__main__':
    for params in [(2,4,1),(2,5,1),(2,6,1),(2,7,1),(3,3,1),(3,4,1),(2,5,2)]:
        check(*params)
