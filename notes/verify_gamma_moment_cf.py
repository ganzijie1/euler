from verify_gamma_million import fmpz,ctx,arb,product
import sys


def partial(x,y,drop):
    global count
    cut=x.bit_length()-drop
    if drop<=600:
        a,b,c,d=1,0,0,1
        while y and x.bit_length()>cut:
            q,r=divmod(x,y)
            assert q>=1
            count+=1
            for v in hits:
                if q>=v:
                    hits[v]+=1
            x,y=y,r
            a,b,c,d=c,d,a-q*c,b-q*d
        return a,b,c,d
    shift=max(0,x.bit_length()-drop-128)
    m=partial(x>>shift,y>>shift,drop//2)
    a,b,c,d=m
    x,y=a*x+b*y,c*x+d*y
    assert x>y>0
    left=x.bit_length()-cut
    if left<=0:
        return m
    shift=max(0,x.bit_length()-2*left-128)
    return product(partial(x>>shift,y>>shift,left),m)


if __name__=='__main__':
    bits=int(sys.argv[1]) if len(sys.argv)>1 else 2000000
    count=0
    hits={k:0 for k in (2,3,4,5,10,12,15,18,20,25,50,100,1000)}
    ctx.prec=bits+128
    s=fmpz(1)<<bits
    h=(arb.const_euler()*s).floor().unique_fmpz()
    assert h is not None
    a,b,c,d=partial(s,h,bits//2-256)
    assert abs(a*d-b*c)==1
    for t in (h,h+1):
        assert a*s+b*t>c*s+d*t>0
    print(bits,count,hits)
