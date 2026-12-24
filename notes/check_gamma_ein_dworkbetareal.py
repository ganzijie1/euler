from check_gamma_ein_dworkbeta import value,mp,fmpq,log,lgamma

for h in range(6,13):
    b=2**h
    y=value(b,b)
    with mp.workdps(b//5+55):
        for d in (3,4,5):
            c=mp.mpf(2)**(-d)
            w=fmpq(h,d)*(value(b,b>>d)-y)+y
            z=(1+c+mp.sqrt(1-6*c+c*c))/2
            f=z-1+mp.log(z-c)-2*mp.log(z)
            main=h*(z-c)*mp.exp(b*f)/(d*b*c*mp.sqrt(2/z**2-1/(z-c)**2))
            error=mp.mpf(int(w.p))/int(w.q)-mp.euler
            assert error>0
            print(h,d,mp.nstr(error/main,9),round(log(int(w.q))/lgamma(b+1),6))
