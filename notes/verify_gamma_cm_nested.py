from verify_gamma_cm_short import calc, compact, Q, ctx, arb, gcd, log
from math import lcm
from sympy import primerange

def reduce_part(a,u,D):
    # D is a divisor of the denominator of a
    d=int(a.q)
    assert d%D==0 and u>0
    z=d//D
    c=gcd(D,int(u.q))
    v=u*(int(u.q)//c)
    t=int(v.p)*(D//c)
    T=t
    while (g:=gcd(T,z))>1:
        T//=g
    step=Q(T,D)
    h=(int(a.p)*pow(T,-1,z))%z
    y=a-step*Q(h,z)
    assert D%int(y.q)==0 and a-step<y<=a
    return y,step,T

def keep_small(a,limit):
    d=int(a.q)
    v=1
    for p in primerange(2,limit+1):
        x=1
        while x*p<=limit:
            x*=p
        v*=gcd(d,x)
    return v

if __name__=='__main__':
    ctx.prec=5000
    for n in [32,64,128,256,512]:
        m=n//4
        a,_=calc(n,m,3)
        for b in [1,2,3]:
            D=keep_small(a,b*n)
            t=Q(10)**(100*n)
            for r in range(1,m+1):
                y,v,T=reduce_part(a,compact(n,r),D)
                if v<t:
                    best=y,r,T
                    t=v
            y,r,T=best
            assert arb.const_euler()>arb(y)
            print(n,b,r,round(log(D),2),round(log(T),2),round(log(int(y.q)),2),round(-float((arb.const_euler()-arb(y)).log()),2))
