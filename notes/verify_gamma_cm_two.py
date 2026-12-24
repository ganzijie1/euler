from verify_gamma_cm_descend import calc, Q, h, log, arb, ctx
from math import prod, gcd

def auxiliary(n,m):
    total=Q(0)
    for j in range(n,n+m+1):
        v=Q(j**(2*m),prod(j*j-k*k for k in range(n,n+m+1) if k!=j))
        total-=v*(h(j)-2*h(2*j)+h(4*j))
    assert total>0
    return total

def order(a):
    a=int(a)
    return (a&-a).bit_length()-1

def unit(u):
    return u*Q(2)**(order(u.q)-order(u.p))

def repair(a,v):
    x=a/v
    d=int(x.q)
    b=d>>order(d)
    t=int(x.p)*pow(b,-1,d//b)%(d//b)
    y=a-v*Q(t,d//b)
    assert y.q%2==1 and a-v<y<=a
    return y

if __name__=='__main__':
    ctx.prec=3000
    for n in [8,16,32,64,128,256,512]:
        m=n//4
        a,d=calc(n,m,3)
        u=auxiliary(n,m)
        y=repair(a,unit(u))
        assert arb.const_euler()>arb(a)
        extra=int(y.q)//gcd(int(y.q),int(a.q))
        print(n,order(a.q),order(u.q),round(log(int(a.q)),2),round(log(int(y.q)),2),round(log(extra),2),round(-float((arb.const_euler()-arb(y)).log()),2))
