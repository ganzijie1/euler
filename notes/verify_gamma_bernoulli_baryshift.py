from math import factorial as f
from flint import fmpq as Q


def test(m,d,r):
    x=m+1+r
    B=2*m+1+d
    c=Q((-1)**m*f(x+m)*f(2*x),x*f(r)*f(B-x)*f(B+x))
    H=[Q(0)]
    for i in range(1,B+1):
        H.append(H[-1]+Q(1,i))
    s=t=Q(0)
    for n in range(x,B+1):
        s+=c
        t+=c*(H[n]-Q(1,2*n))
        c*=-Q((n+x)*(n+m+1)*(B-n),(n-x+1)*(n-m)*(B+n+1))
    assert s==int(r==d)
    a=(H[B]+H[m]+H[m+d])/2 if r==d else -Q(f(2*m+1+r)*f(m+r)*f(m)*f(d-r-1),2*f(m+d-r)*f(B)*f(m+d))
    assert t==a,(m,d,r,a,t)
    return 1


if __name__=='__main__':
    print(sum(test(m,d,r) for m in range(1,32) for d in range(15) for r in range(d+1)))
