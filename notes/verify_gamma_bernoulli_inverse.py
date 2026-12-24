from flint import fmpq as Q, arb,ctx
from math import comb,isqrt


def inverse(M):
    b=[Q(0)]+[Q(1,2*j*(2*j+1)*comb(2*j,j)) for j in range(1,M+1)]
    a=[Q(1)]
    for k in range(1,M+1):
        a.append(sum(b[k-j]*a[j] for j in range(k)))
    return a


def T(a,m,n):
    t=sum(Q(1,k) for k in range(1,n+1))-Q(1,2*n)
    exact=arb.const_euler()+arb(n).log()
    u=Q(1,n*n-1)
    for k in range(1,m+1):
        t+=(-1)**(k-1)*u*a[k]
        u*=Q(2*k*(2*k+1),n*n-(k+1)**2)
        err=(-1)**k*(exact-t)
        assert err>0 and err<u*a[k+1]
    return t


def vp(x,p):
    x=int(x)
    assert x
    i=0
    while x%p==0:
        x//=p
        i+=1
    return i


if __name__=='__main__':
    ctx.prec=3500
    m=210
    a=inverse(m+1)
    ps=[2,3,5,7]
    for p in ps:
        for k in range(1,m+1):
            v=vp(a[k].p,p)-vp(a[k].q,p)
            assert v*(p-1)>=-2*k
            if 2*k%(p-1)==0:
                assert v*(p-1)==-2*k
    R=6*T(a,m,2*m)-sum((1+(p==2))*T(a,m-isqrt(m),2*m*p) for p in ps)
    assert arb.const_euler()>R
    print([vp(R.q,p) for p in ps],float(arb(R.q).log()/m),
          float(-(arb.const_euler()-R).log()/m))
