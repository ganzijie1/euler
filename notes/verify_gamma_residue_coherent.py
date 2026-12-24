"""Check trace, congruences, and the real error by rigorous ball arithmetic."""
from flint import arb, ctx

ctx.prec=512
u=arb(10)/17


def evaluate(coeff,x):
    y=arb(0)
    for b in reversed(coeff):
        y=y*x+b
    return y


def check(c):
    coeff=[1]
    for n in range(1,14):
        d=1<<n
        a=u.root(d)
        target=(c-(1-a).log())*d
        even=evaluate(coeff,a*a)
        values=[a**i for i in range(1,d,2)]
        b=int(float((target-even)/(17*sum(values)))//1)
        v=[0]*d
        v[::2]=coeff
        v[1::2]=[17*b]*(d//2)
        residual=target-even-17*b*sum(values)
        for i,h in enumerate(values):
            if residual<17*h:
                break
            v[2*i+1]+=17
            residual-=17*h
        assert residual>=0 and residual<17
        block=[0,1]
        for j in range(n-1):
            w=evaluate(block,a)
            q=residual/(17*w)
            m=int(float(q)//1)
            frac=q-m
            # 6*(1-sqrt(10/17))>1
            lo,hi=0,d//4
            while hi-lo>1:
                s=(lo+hi)//2
                if 6*(1-a**(2*s))<=frac:
                    lo=s
                else:
                    hi=s
            for i,t in enumerate(block):
                v[i]+=17*(m+6)*t
                v[i+2*lo]-=17*6*t
            residual-=17*w*(m+6*(1-a**(2*lo)))
            assert abs(residual)<17*w*6*(1-a*a)
            block=block+[-z for z in block]
        assert v[::2]==coeff and v[0]==1
        assert all(z%17==0 for z in v[1:])
        err=abs(evaluate(v,a)/d+(1-a).log()-c)
        assert err<arb(2)**(-(n*n//2)+4)
        if n>=10:
            print(n,float(err),max(map(abs,v)))
        coeff=v


if __name__=='__main__':
    check(arb(0))
    check(arb.const_euler())
