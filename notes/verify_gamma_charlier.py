from fractions import Fraction
import mpmath as mp

def approximant(n):
    u, v = Fraction(1), Fraction(0)
    a = Fraction(1)
    for j in range(1,n):
        u, v = v, Fraction(j,n)*(v-u)
        a += (1+v)/(j+1)
    return a

def test():
    for h in range(1,11):
        n = 2**h
        d = approximant(n).denominator
        assert (d & -d).bit_length()-1 == n*h-(n-1-h)
    mp.mp.dps=260
    beta=mp.sqrt(3)/2-2*mp.pi/3
    for n in (64,128,256,512,1024):
        a=approximant(n)
        err=mp.mpf(a.numerator)/a.denominator-mp.euler-mp.log(n)
        scaled=n*mp.exp(mp.mpf(n)/2)*err
        pred=2*mp.cos(n*beta+mp.pi/4)/mp.root(3,4)
        print(n,mp.nstr(scaled,10),mp.nstr(pred,10))
        assert abs(scaled-pred)<6/n

if __name__=='__main__':
    test()
