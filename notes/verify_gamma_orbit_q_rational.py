from flint import fmpq,arb,ctx


def term(k):
    n = 1<<k
    d = n//16
    x = y = fmpq(1)
    total = fmpq(1)
    for j in range(1,d):
        x,y=y,y-x*j/n
        total+=y/(j+1)
    return total, y


if __name__=='__main__':
    ctx.prec=1024
    for k in range(5,17):
        n=1<<k
        t,b=term(k)
        v=term(k+1)[0]
        y=2*((k+2)*t-(k+1)*v)
        den=int(y.q)
        e=(den&-den).bit_length()-1
        assert e==(k+1)*(n//16)+k-4-(((k+1)&(-k-1)).bit_length()-1)
        err=arb.const_euler()-arb(y)
        assert err>0
        print(k,e,float(err*n/(k*arb(b))))
