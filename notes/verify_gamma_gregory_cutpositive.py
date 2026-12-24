from flint import ctx,arb,acb
ctx.prec=96


def ratio(x,t):
    # Divide the imaginary part of Q by the imaginary part of X.
    a,b=x.real,x.imag
    return (-5+12*t+(t-1)*(-76+2*a*(-266+985*t)
            +(3*a*a-b*b)*(-324+18*t-786*t*t)
            +4*a*(a*a-b*b)*(-126-189*t+500*t*t-1080*t*t*t)))


def verify():
    from sympy import symbols,I,expand,im
    a,b,s=symbols('a b s',real=True)
    x=a+I*b
    v=s*x
    q=-5*x+12*v-1+(v-x)*(-266*x+18*x*v+500*x*v**2-324*x**2-189*x**2*v-126*x**3+(12*v-1)*(76-73*v-90*v**2))
    from types import SimpleNamespace
    assert expand(im(expand(q))-b*ratio(SimpleNamespace(real=a,imag=b),s))==0
    g=arb.const_euler()
    assert ratio(acb(arb(-1,'0.0006'),arb(0,'0.0006')),arb(0,'1e-12'))>0
    assert ratio(acb(2*g-1+arb(0,'.000001'),arb(0,'.000001')),arb(1,'1e-7'))>0
    stack=[(-8192,-60),(-60,20)]
    count=0
    while stack:
        l,r=stack.pop()
        m=(l+r)/2
        a=arb(m)
        t=1/(1+(-a).exp())
        w=t*(g-t.log()+acb(a,arb.pi()).expint(1))
        h=(r-l)/2
        T=1/(1+(-arb(r)).exp())
        R=arb(m,h)
        den=abs(acb(R,arb.pi()))
        bound=(abs(w)+h*(T+1/den))*arb(2*h).exp()
        err=2*h*(bound+T+1/den)
        x=2*w-1+acb(arb(0,err),arb(0,err))
        ti=t+arb(0,h*T)
        if ratio(x,ti)>0:
            count+=1
        else:
            assert h>1e-10,(l,r,x,ti)
            stack.extend([(l,m),(m,r)])
    print(count)


if __name__=='__main__':
    verify()
