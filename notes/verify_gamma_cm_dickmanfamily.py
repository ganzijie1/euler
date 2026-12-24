from flint import fmpq as Q,fmpq_poly as P
from math import factorial
N=82
t=P([0,1])
E=P([0]+[Q((-1)**(i+1),i*factorial(i)) for i in range(1,N+1)])
def exp_series(b):
    a=[Q(1)]
    for n in range(1,N+1):
        a.append(sum(i*b[i]*a[n-i] for i in range(1,n+1))/n)
    return P(a)
def mul(a,b):
    return (a*b).truncate(N+1)
def power(a,k):
    r=P([1])
    while k:
        if k%2:r=mul(r,a)
        a=mul(a,a)
        k//=2
    return r
count=0
for c in [Q(1,8),Q(-1,32),Q(1,256)]:
    P0=c*(1+2*t)
    R=exp_series(-t-3*sum((-1)**(i-1)*Q(1,i*16**i)*t**(2*i) for i in range(1,N//2+1)))
    W=exp_series(E+mul(P0,R)-c)
    psi=t
    logS=P([])
    a=[0]
    corr=[0]
    w=P([1])
    for n in range(1,N+1):
        w=mul(w,W)
        h=mul(w,psi.derivative())
        a.append(h[n-1]/n)
        corr.append(mul(h,logS)[n-1])
    for p in [5,7,11,13,17,19,23,29,31,37]:
        for n in range(p+1,N+1):
            q,d=divmod(n,p)
            if not d:continue
            x=factorial(p*q)*p**q*a[n]-d**q*(1+p*q+Q(3*p*q*(q-1),4*d))*a[d]-p*q*d**(q-1)*corr[d]
            assert int(x.p)%(p*p)==0 and int(x.q)%p,(p,n,x)
            count+=1
print('analytic family tests',count)


