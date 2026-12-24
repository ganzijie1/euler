from verify_gamma_cm_gregoryterminal import data,x,ctx,arb,gcd
from math import isqrt
from sympy import gcdex,factorint
def check(p):
    T,D,b=data(p)
    J=p//8
    ctx.prec=6*p
    def val(P):
        return sum(T[i]*c for i,c in enumerate((P//x)(1-x)) if c)
    a=(p//4).bit_length()-1
    P=b[0]*((a+1)*x**(2**a)-a*x**(2**(a+1)))
    s=val(P)
    old=1
    for r in range(1,J+1):
        assert (s*D[r]).denominator==1
        w=-int(s*D[r])*pow(int(T[r]*D[r]),-1,b[r])%b[r]
        g=gcd(2**r-1,b[r])
        old*=g
        U=x*0
        if r<=isqrt(p)//4:
            h=g
            terms=[]
            for t in range(3,r+2):
                if h==1:break
                u,v,z=map(int,gcdex(h,1-t**r))
                a=p//(2*t)
                F=x**a*(1-x)**r
                terms=[(a*u%g,B) for a,B in terms]+[(v%g,F-F(x**t))]
                h=z
            assert h==1
            U=sum(((c*w%g)*B for c,B in terms),x*0)
            vals={}
            for i,c in enumerate(U):
                if c:
                    for l,e in factorint(i).items():vals[l]=vals.get(l,0)+int(c)*e
            assert not any(vals.values())
        else:
            U=(w%g)*x**(p//3)*(1-x)**r
        w-=int((U(1-x))[r])
        assert w%g==0
        z=w//g*pow((1-2**r)//g,-1,b[r]//g)%(b[r]//g)
        F=x**(p//3)*(1-x)**r
        U+=z*(F-F(x**2))
        P+=U
        s+=val(U)
        assert (s*D[r+1]).denominator==1
    assert val(P)==s and P.degree()<p and P(1)==b[0]
    assert int((s-b[0]//p)*D[J+1])%p==0
    print(p,b[0],old,(s+arb.const_euler()*b[0]).str(6),flush=True)
if __name__=='__main__':
    for p in (43,97,149,251,503,1009):
        check(p)
