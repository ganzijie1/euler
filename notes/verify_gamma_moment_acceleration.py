from verify_gamma_moment_projection import gram, R, Mat, fac, comb
from flint import arb,ctx


def correction(n,m,x):
    if not m:
        return R(0)
    e=[R((m+2)**i,fac(i)) for i in range(m+1)]
    h=[]
    for j in range(m):
        d=j+1
        u=sum(e[d-2*i]*R((-1)**i,fac(i)) for i in range(d//2+1))
        u-=R((m+1)**d,fac(d))
        if d>=2:
            u+=R((m+1)**(d-2),fac(d-2))
        h.append(2*u-sum(comb(4,i)*h[j-i] for i in range(1,min(j,4)+1)))
    assert h[0]==2
    return sum(x[k]*h[j]*comb(4,i)*R(fac(2*k+j+i),(m+2)**(2*k+j+i+1))
               for k in range(n+1) for j in range(m) for i in range(5))


def check(n):
    b=Mat([[1]+[0]*n]).transpose()
    x=gram(n).solve(b).entries()
    x=[t/x[0] for t in x]
    a=-2-sum(x[1:])
    for k in range(1,n+1):
        x[k]/=fac(k-1)+2*fac(2*k+1)-2*fac(2*k-1)
    for m in [0,1,2,4,8,16]:
        y=a+correction(n,m,x)
        err=arb.const_euler()-arb(y)
        print(n,m,y.q.bit_length(),err.str(7))


if __name__=='__main__':
    ctx.prec=100
    for n in [4,8,16,32]:
        check(n)
