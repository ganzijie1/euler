from flint import ctx, arb, acb
ctx.prec=96


def lens(x,v):
    return 1+x-5*v+11*x*v-4*v*v


def certify():
    g=arb.const_euler()
    assert g>arb('0.577') and g<arb('0.578')
    y=2*g-1+acb(arb(0,'0.000001'),arb(0,'0.000001'))
    z=lens(y,y)
    assert abs(z)<1 and abs(1-z)<1
    stack=[(-60,20)]
    count=0
    while stack:
        l,r=stack.pop()
        m=(l+r)/2
        a=arb(m)
        t=1/(1+(-a).exp())
        w=t*(g-t.log()+acb(a,arb.pi()).expint(1))
        err=8*(r-l)/2
        x=2*w-1+acb(arb(0,err),arb(0,err))
        v=x*(t+arb(0,(r-l)/8))
        p=lens(x,v)
        if abs(p)<1 and abs(1-p)<1:
            count+=1
        else:
            assert r-l>1e-8,(l,r,p)
            stack.extend([(l,m),(m,r)])
    print(count)


if __name__=='__main__':
    certify()
