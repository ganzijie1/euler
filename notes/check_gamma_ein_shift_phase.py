from check_gamma_ein_shift_twosided import approx,arb,ctx,comb,isqrt
import mpmath as mp

ctx.prec=340
mp.mp.dps=90
for m in [100,400,800,1600,2400,3200]:
    for b in [isqrt(m//2),isqrt(m//2)+1]:
        t=approx(m,b)
        e=mp.mpf(int(t.p))/int(t.q)+mp.euler+mp.log(2)
        R=mp.sqrt(m/2)
        c=b/R
        u=mp.acos(-c/2)
        a=mp.exp(-.5j*u-c/2*mp.exp(-1j*u)-mp.exp(-2j*u)/4)
        scale=(-1)**b*(2*R)**b/(comb(m+b,b)*R*mp.sqrt(mp.sin(u)))
        main=(a*mp.exp(1j*(2*R*mp.sin(u)+b*u-mp.pi/4))).real
        print(m,b,mp.nstr(e/scale,7),mp.nstr(main,7),mp.nstr(R*(e/scale-main),6))
