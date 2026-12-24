from verify_gamma_cm_gregoryterminal import data,x,gcd,lcm,ctx,arb


def run(p,k):
    J=p//8
    n=p-1
    T,D,b=data(p)
    ctx.prec=5*p+100
    def val(F):
        return sum(T[i]*v for i,v in enumerate((F//x)(1-x)) if v)
    L=k*b[0]
    h=(p//4).bit_length()-1
    P=L*((h+1)*x**(2**h)-h*x**(2**(h+1)))
    s=val(P)
    for r in range(1,n-1):
        d=n-r
        if r>=2:
            assert r*(r-1)*lcm(*range(1,d//2+2))%b[r]==0
        a=p//3 if r<=J else d//2
        U=x**a*(1-x)**r
        if r<=J:
            U-=U(x**2)
        v=val(U)
        g=gcd(1-2**r,b[r]) if r<=J else 1
        z=int(D[r]*v)
        assert gcd(z,b[r])==g
        q=b[r]//g
        c=-int(D[r]*s)*pow(z//g,-1,q)%q
        P=P*g+U*c
        s=s*g+v*c
        L*=g
    assert val(P)==s and P(1)==L and P.degree()<p
    M=2*(p-1)*(p-2)
    assert D[n-1]==M and (M*s).denominator==1
    c=-int(M*s)*pow(p,-1,M)%M
    if 2*c>M:
        c-=M
    S=s+c*T[n-1]
    assert S.denominator==1 and int(S)%p==L//p%p
    err=(arb.const_euler()*L+s)/p
    test=(arb.const_euler()+arb(1)/p)*(L//p)-arb(c)/M
    assert (test-err).contains((L//p-int(S))//p)
    print(p,k,c,M,err.str(5),flush=True)


if __name__=='__main__':
    for p in (31,43,107,157,251,503):
        for k in (1,p-1):
            run(p,k)
