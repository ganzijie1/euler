from flint import fmpq as Q, fmpq_poly as Poly
from math import comb,factorial
import sys
ks=[int(s) for s in sys.argv[1:]] or [7,13,19,31,43,61]
a=[Q(0),Q(1)]
e=[Q(1)]
for i in range(1,5*max(ks)+2):
    e.append(sum(j*a[j]*e[i-j] for j in range(1,i+1))/i)
    a.append(sum(a[j]*e[i+1-j] for j in range(1,i+1))/i)
c=[j*x for j,x in enumerate(a)]
def C(p):
    return sum(x*y for x,y in zip(p.coeffs(),c))
def A(p):
    return sum(x*y for x,y in zip(p.coeffs(),a[1:]))
t=Poly([0,1])
def kernel(n,b):
    z=2*t/b-1
    p,q=Poly([1]),z
    for i in range(1,n):
        p,q=q,2*z*q-p
    return ((1-q)//(1-z))**4
for k in ks:
    left,right=Q(1),Q(2)
    while (right-left)*k*k>1:
        mid=(left+right)/2
        T=kernel(k,mid)
        if A((t-mid)*T)>0:
            left=mid
        else:
            right=mid
    P=kernel(k,left)
    assert A((t-left)*P)>0
    M=10**k*factorial(k-2)
    H=Poly([-sum(Q(1,j) for j in range(1,k-1))]+[Q((-1)**(j+1)*comb(k-2,j),j) for j in range(1,k-1)])+t**k/M
    assert C(P)>0 and C(H)>0
    u=C(P*H)/C(P)
    v=A(P*t)/A(P)
    assert v>1
    x=(v-1)/(v+1)
    lo=2*sum(x**j/j for j in range(1,2*k,2))
    r=min(Q(int(u*d)+1,d) for d in range(1,k+1))
    w=(r*C(P)-C(P*H))/C(H)
    scale=r.q/C(P)
    assert w>0 and scale*C(P)==r.q and scale*(C(P*H)+w*C(H))==r.p
    gap=(r-lo)*r.q
    print(k,r,'strict upper bound on form',Q(int(gap*10**8)+1,10**8),flush=True)
