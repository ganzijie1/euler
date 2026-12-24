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
for R in [1+t*2,P([1]*N),P([(-1)**j for j in range(N)]),P([(j+1)**2 for j in range(N)])]:
    H=mul(R,exp_series(-t)).integral()
    W=exp_series(E+H)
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
        delta=R[0]+sum(factorial(i)*R[i] for i in range(p))
        for n in range(p+1,N+1):
            q,d=divmod(n,p)
            if not d:continue
            x=factorial(p*q)*p**q*a[n]-d**q*(1+p*q+Q(3*p*q*(q-1),4*d))*a[d]-p*q*d**q*delta*a[d]
            assert int(x.p)%(p*p)==0 and int(x.q)%p,(p,n,x)
            count+=1
print('laplace tests',count)




