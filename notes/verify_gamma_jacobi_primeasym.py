"""Check the harmonic axis and the two inverse transforms exactly."""
from math import comb
from flint import fmpq as Q
from sympy import primerange


def check(p,h):
    m=a=2*h
    c=[Q(0)]*(p+1)
    for i in range(m+3):
        t=a+i
        y=t*comb(2*t+m-1,m)*(-1)**i*comb(m+2,i)
        c[2*t-1]+=y
        c[t-1]-=y
    H=A=Q(0)
    for n,x in enumerate(c):
        A+=H*x
        H+=Q(1,n+1)
    r=Q((a+m+2)*(2*a+m)*(2*a+m+1),(2*a+2*m+2)*(2*a+2*m+3))
    assert A==(a-r)/((m+2)*comb(2*a+2*m+1,m+2)) and A
    assert sum(c)==0 and sum(x/(n+1)**2 for n,x in enumerate(c))==0
    assert all(sum(x/(n+1+i) for n,x in enumerate(c))==0 for i in range(h))
    u=[-x/((n+1)*comb(p,n)) for n,x in enumerate(c[:-1])]
    z=[Q(0)]+[(-1)**(j-1)*sum(x*comb(p,n+j) for n,x in enumerate(u))
                for j in range(1,p+1)]+[Q(0)]
    assert not any(z[:h+1]+z[p-h+1:])
    for j in range(p+1):
        w=(-1)**j*sum(x*Q(comb(p+1,n+j+1),comb(p,n)) for n,x in enumerate(c))
        assert w==(p+1-j)*z[j]+j*z[j+1]


if __name__=='__main__':
    for p in primerange(47,160):
        for h in [p//20,p//10]:
            check(p,h)
    print('axis, moments and inverse transforms checked')
