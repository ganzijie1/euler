"""Ball arithmetic check of two limits with the same local valuation pattern."""
from flint import arb, acb, ctx
ctx.prec=320


def value(d,x):
    h=0
    v=0
    t=1
    for k in range(1,d+1):
        v+=t
        t*=x
        h+=t/k
    return h-v.log()


def check(d,c,B):
    low=0
    high=B
    while high-low>1:
        mid=(high+low)//2
        z=value(d,arb(mid)/B)
        if z<c:
            low=mid
        else:
            assert z>c
            high=mid
    A=low//98*98+49
    assert B%49==1 and A%49==0 and A%2==1
    assert (27-20)%49==7 and (1-d)%2
    alpha=(arb(20)/27).root(d)
    M=arb(0)
    for j in range(d):
        u=acb(0,arb.pi()*2*j/d).exp()
        x=(A+alpha*u)/B
        y=value(d,x)
        error=abs(y-c)
        assert error<arb(2)**(-96)
        M=M.max(error)
    return float(M)


if __name__=='__main__':
    B=2**126
    for d in (2,4,8,16,32,64,128):
        print(d,check(d,arb(1)/2,B),check(d,arb.const_euler(),B))
