from flint import fmpq,arb,ctx
from math import comb,isqrt,factorial

def approx(m,b):
    y=fmpq(1)
    c=comb(m+b,b)
    s=fmpq(0)
    for i in range(1,m+1):
        y/=2*i-1
        s+= (1+(-1)**i*y*fmpq(comb(m+b,b+i),c))/i
    y=fmpq(1)
    for i in range(1,b+1):
        y*=2*i-1
        s-=(1+y*fmpq(comb(m+b,b-i),c))/i
    return s

def vp(t):
    a,b=abs(int(t.p)),int(t.q)
    return (a&-a).bit_length()-(b&-b).bit_length()

if __name__=='__main__':
    ctx.prec=256
    for m in (20,50,100,200,400,800,1600):
        b=isqrt(m//2)
        t=approx(m,b)
        e=arb(t)+arb.const_euler()+arb(2).log()
        h=(m+b)//2-4*(m+b).bit_length()
        diff=vp(t-approx(m+1,b))
        assert diff>=h
        print(m,b,e.str(7),diff,int(t.q).bit_length())
