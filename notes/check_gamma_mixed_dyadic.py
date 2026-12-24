from flint import fmpq,arb,ctx
from math import log
from sympy import primerange


def check(k,d):
    m=1<<k
    M=m<<(d+1)
    q=[fmpq(1)]
    for s in range(1,d+1):
        a=4**s
        q=[(a*x-y)/(a-1) for x,y in zip([0]+q,q+[0])]
    tau=k+sum(j*x for j,x in enumerate(q))
    p=[(1+tau)*y-tau*x for x,y in zip([0]+q,q+[0])]
    assert sum(p)==1 and sum((k+j)*x for j,x in enumerate(p))==0
    for s in range(1,d+1):
        assert sum(x/(4**(s*j)) for j,x in enumerate(p))==0
    t=3
    K=sum(x/(4**j*m*m+t) for j,x in enumerate(q))
    exact=fmpq(t**d,4**(d*(d+1)//2)*m**(2*d+2))
    for j in range(d+1):
        exact/=1+fmpq(t,4**j*m*m)
    assert K==exact
    h=[fmpq(0)]
    for j in range(1,M+1):
        h.append(h[-1]+fmpq(1,j))
    r=sum(x*(h[m<<j]-fmpq(1,2*m<<j)) for j,x in enumerate(p))
    assert arb.const_euler()>r
    for prime in primerange(max(3,M//8+1,int(M**0.5)+1),M+1):
        if any(x.q%prime==0 for x in p):
            continue
        local=sum(x*h[(m<<j)//prime] for j,x in enumerate(p))
        assert (prime*r-local).p%prime==0
        assert (r.q%prime==0)==(local.p%prime!=0)
    return r.q.bit_length()*log(2)/M


if __name__=='__main__':
    ctx.prec=512
    for s in range(4,15):
        values=[check(s-d-1,d) for d in range(s-1)]
        print(s,len(values),round(min(values),4),round(max(values),4))
