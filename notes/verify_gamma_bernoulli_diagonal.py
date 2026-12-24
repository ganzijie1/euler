from flint import arb,ctx,arb_mat
from math import comb
from verify_gamma_bernoulli_inverse import inverse,Q,vp


def U(m,n):
    return Q(comb(2*m,m),2*m*comb(n+m,m)*comb(n-1,m))


def H(m,p,t,theta):
    n=2*m
    b=[arb(0),arb(1)]
    for i in range(2,2*t):
        b.append((theta+2)*b[-1]-b[-2])
    b=[-x for x in b]
    def B(k):
        return sum(w*U(k,n+i) for i,w in enumerate(b))
    def F(k):
        return sum(theta**(-r)*U(r,2*k) for r in range(1,k+1))
    z=B(m+1)+sum(theta**(-r)*U(m+r,n+2*t) for r in range(1,t+1))
    check=F(m+t)-F(m)-theta**(-m)*z+B(1)
    assert check.contains(0) and abs(check)<arb(2)**-140
    return z/U(m,n)


if __name__=='__main__':
    ctx.prec=1400
    for p in [3,5,7,11]:
        d=(p-1)//2
        ts=[-4*(arb.pi()*j/p).sin()**2 for j in range(1,d+1)]
        det=arb_mat([[H(60,p,2*p*i,t) for t in ts] for i in range(1,d+1)]).det()
        assert not det.contains(0)
        print(p,det.str(7))
    a=inverse(300)
    for m in [30,60,90,120,150,180,210,240,270,300]:
        q=sum(Q(1,k) for k in range(1,2*m+1))-Q(1,4*m)
        q+=sum((-1)**(k+1)*a[k]*U(k,2*m) for k in range(1,m+1))
        print(m,[vp(q.q,p) for p in [3,5,7,11]])
