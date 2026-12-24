from flint import fmpq
from math import log,lgamma
import mpmath as mp


def value(b,x):
    y=fmpq(1)
    s=fmpq(-1,b)
    for k in range(1,b+1):
        y*=fmpq(-(b-k+1)*x,k*(b+k-1))
        s-=y/k
    return s


if __name__=="__main__":
    for h in range(3,13):
        b=2**h
        v=h*value(b,b//2)-(h-1)*value(b,b)
        with mp.workdps(b+40):
            err=mp.mpf(int(v.p))/int(v.q)-mp.euler
            z=(3+mp.sqrt(-7))/4
            f=z-1+mp.log(z-mp.mpf('0.5'))-2*mp.log(z)
            amp=(2*z-1)/mp.sqrt(2/z**2-1/(z-mp.mpf('0.5'))**2)
            rem=b*(err*b/(2*h*mp.exp(b*f.real))-(amp*mp.exp(1j*b*f.imag)).real)
            print(h,round(log(int(v.q))/lgamma(b+1),6),mp.nstr(mp.log(abs(err))/b,9),
                  mp.nstr(mp.log(abs(err)*int(v.q))/b,9),mp.nstr(rem,8),flush=True)
