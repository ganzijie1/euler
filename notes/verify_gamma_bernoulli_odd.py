from math import factorial as f,lcm,log,prod
from flint import fmpq as Q


def check(m):
    assert m%2==0
    H=[Q(0)]
    for j in range(1,4*m+4):
        H.append(H[-1]+Q(1,j))
    for step in [1,2]:
        a=m+1
        d=1
        s=t=Q(0)
        err=Q(1)
        for i in range(m+1):
            n=a+2*i
            x=Q((-1)**(m-i)*n*f(a+i-1)*prod(n*n-(j*step)**2 for j in range(1,m+1)),
                4**m*f(i)*f(m-i)*f(a+i+m))
            err*=Q((i*step)**2 if i else 1,n*n)
            s+=x
            t+=x*(H[n]-Q(1,2*n))
            d=lcm(d,int(x.q))
        assert s==1
        print(m,step,*(round(x/m,5) for x in [log(d),log(lcm(d,int(t.q))),log(int(err.q))-log(int(err.p))]))


if __name__=='__main__':
    for m in [20,40,80,160,320,640]:
        check(m)
