import mpmath as mp
mp.mp.dps=45
for c in (2,3):
    root=mp.sqrt(mp.mpf(4-c)/(c-1))
    f=lambda y:1/(1+y*y)-c/(4+y*y)
    derivative=mp.diff(f,root)
    shift=1+root*mp.diff(f,root,2)/(4*derivative)
    print(c,mp.nstr(shift,15))
    for k in (5,8,11,14):
        X=2**k
        m=int(mp.nint(mp.pi*root*X-shift))
        a=2*m+2
        def density(t):
            y=a+mp.sqrt(a)*t
            if y<=0:
                return 0
            return mp.sqrt(a)*mp.exp((a-1)*mp.log(y)-y-mp.loggamma(a))*f(y/(2*mp.pi*X))/(-mp.expm1(-y))
        out=mp.quad(density,[-15,-5,0,5,15])*mp.pi*X/derivative
        err=out-(m-mp.pi*root*X+shift)
        print(k,m,mp.nstr(err,7),mp.nstr(X*err,7),flush=True)
        assert abs(X*err)<2
