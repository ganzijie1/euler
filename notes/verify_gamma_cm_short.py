from verify_gamma_cm_two import calc, Q, h, log, arb, ctx, gcd, unit, repair
from math import factorial

def compact(n,m):
    assert m>=1
    v=Q(0)
    for j in range(n,n+m+1):
        b=Q((-1)**(n+m-j)*2*j**(2*m-1)*factorial(j+n-1),factorial(j-n)*factorial(m+n-j)*factorial(j+n+m))
        v+=b*(h(j)-h(2*j))
    assert v>0
    return v

if __name__=='__main__':
    ctx.prec=3000
    for n in [16,32,64,128,256,512]:
        m=n//4
        a,d=calc(n,m,3)
        for r in [m,3*m//4,m//2]:
            u=compact(n,r)
            assert u>0
            y=repair(a,unit(u))
            extra=int(y.q)//gcd(int(y.q),int(a.q))
            print(n,r,round(log(int(a.q)),2),round(log(int(y.q)),2),round(log(extra),2),round(-float((arb.const_euler()-arb(y)).log()),2))
