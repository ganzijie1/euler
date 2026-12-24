from verify_gamma_cm_gregoryterminal import data,x,ctx,arb,gcd
from math import isqrt
from sympy import gcdex,factorint
def check(N):
    T,D,b=data(N)
    ctx.prec=6*N
    def val(P):
        return sum(T[i]*c for i,c in enumerate((P//x)(1-x)) if c)
    h=(N//4).bit_length()-1
    w=2**h
    F=x**(w-1)*(1-x)**2
    P=b[0]*((h+1)*x**w-h*x**(2*w)+(h+2)*(F-F(x**2)))
    s=val(P)
    J=isqrt(N)//4
    for r in range(1,J+1):
        assert (s*D[r]).denominator==1
        y=-int(s*D[r])*pow(int(T[r]*D[r]),-1,b[r])%b[r]
        g=gcd(2**r-1,b[r])
        h0=g
        terms=[]
        for t in range(4,2*r+3,2):
            if h0==1:break
            u,v,h0=map(int,gcdex(h0,(-1)**r*(1-t**r)))
            terms=[(a*u%g,k) for a,k in terms]+[(v%g,t)]
        assert h0==1
        terms=[(a*y%g,t) for a,t in terms]
        z=y-sum(a*(-1)**r*(1-t**r) for a,t in terms)
        assert z%g==0
        terms.append((z//g*pow((-1)**r*(1-2**r)//g,-1,b[r]//g)%(b[r]//g),2))
        for c,t in terms:
            a=2*round(((N/3 if t==2 else N/(2*t))-1)/2)+1
            W=x**a*(1-x)**r*(1-2*x)**(r%2)
            U=W-W(x**t)
            assert c>=0 and U.degree()<N and U(-1)<0
            P+=c*U
            s+=c*val(U)
        assert (s*D[r+1]).denominator==1
    assert P(1)==b[0] and val(P)==s
    v={}
    for i,c in enumerate(P):
        if c:
            for q,e in factorint(i).items():v[q]=v.get(q,0)+e*c
    assert not any(v.values())
    error=s+b[0]*arb.const_euler()
    assert error>0
    print(N,J,b[0],int(s.denominator).bit_length(),error.str(6),flush=True)
if __name__=='__main__':
    for n in (97,144,149,251,503,720,1009):check(n)
