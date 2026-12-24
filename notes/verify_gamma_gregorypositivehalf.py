from verify_gamma_cm_gregoryterminal import data,x,ctx,arb,gcd
from sympy import factorint
def check(N):
    T,D,b=data(N)
    ctx.prec=6*N
    def val(P):
        return sum(T[i]*c for i,c in enumerate((P//x)(1-x)) if c)
    h=(N//4).bit_length()-1
    w=2**h
    F=x**(w-1)*(1-x)**2
    L=b[0]
    P=L*((h+1)*x**w-h*x**(2*w)+(h+2)*(F-F(x**2)))
    s=val(P)
    J=2*N//5
    for r in range(1,J+1):
        assert (s*D[r]).denominator==1
        g=gcd(2**r-1,b[r])
        m=b[r]//g
        a=2*round(((N/3 if r<=N/100 else N/20)-1)/2)+1
        W=x**a*(1-x)**r*(1-2*x)**(r%2)
        U=W-W(x**2)
        assert U.degree()<N and U(-1)<0
        v=val(U)
        assert (v*D[r]).denominator==1 and gcd(int(v*D[r]),b[r])==g
        c=-int(s*D[r])*pow(int(v*D[r])//g,-1,m)%m
        P=g*P+c*U
        L*=g
        s=g*s+c*v
        assert (s*D[r+1]).denominator==1
    assert P(1)==L and val(P)==s
    z={}
    for i,c in enumerate(P):
        if c:
            for q,e in factorint(i).items():z[q]=z.get(q,0)+e*c
    assert not any(z.values())
    error=s+L*arb.const_euler()
    assert error>0
    print(N,J,L.bit_length(),D[1].bit_length(),int(s.denominator).bit_length(),error.str(6),flush=True)
if __name__=='__main__':
    for n in (97,149,191,251,383,503,1009,587,733,809,1151,1489):check(n)
