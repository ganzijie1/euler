from flint import fmpq as Q,arb,ctx
from math import factorial,comb,lcm,log


def check(m):
    n=2*m+1
    s=Q(0)
    f=Q(0)
    d=1
    error=arb(0)
    H=Q(0)
    for k in range(1,n+1):
        H+=Q(1,k)
        if k<=m:
            continue
        x=Q((-1)**(n-k)*2*factorial(k+m)**2,
            factorial(k-m-1)**2*factorial(n-k)*factorial(n+k))
        s+=x
        f+=x*(H-Q(1,2*k))
        d=lcm(d,int(x.q))
        error+=x*arb(k).log()
    assert s==1
    assert f==sum(Q(1,k) for k in range(1,m+1))+H/2
    error+=arb.const_euler()-f
    assert 0<error<arb(Q(factorial(m)**4,factorial(n)**2))
    print(m,round(log(d)/m,5),round(log(lcm(d,int(f.q)))/m,5),float(-error.log()/m),flush=True)


if __name__=='__main__':
    ctx.prec=8000
    for m in [10,20,40,80,160,320,640]:
        check(m)
