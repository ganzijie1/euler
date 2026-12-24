from math import comb, factorial
import mpmath as mp


def check(h, x):
    t = x/2
    def Y(a):
        return mp.exp(-t)*mp.gamma(a)*mp.hyperu(a,1,x)
    def lag(s):
        return sum(comb(h,j)*(-s)**j/factorial(j) for j in range(h+1))
    B = mp.exp(-t)*sum(comb(h,j)*(-x)**j/factorial(j)
                       *(2*mp.harmonic(j)-mp.harmonic(h)-mp.euler-mp.log(x))
                       for j in range(h+1))
    eps = mp.mpf("1e-26")
    finite = (Y(-h+eps)+Y(-h-eps))/2
    assert abs(B-finite)<mp.mpf("1e-40")
    P = mp.mpf(0)
    previous = mp.mpf(0)
    for j in range(1,h+1):
        previous = (x*previous*(-1)-1)/j
        P += (-1)**j*comb(h,j)*previous
    Aplus, Aminus = mp.exp(t)*lag(-x), mp.exp(-t)*lag(x)
    assert abs(Aplus*mp.e1(x)-mp.exp(-t)*P-Y(h+1))<mp.mpf("1e-55")
    R = mp.exp(t)*B+(mp.euler+mp.log(x))*lag(x)
    lhs = Aplus*finite-Aminus*Y(h+1)
    rhs = lag(-x)*R+mp.exp(-x)*lag(x)*P-lag(x)*lag(-x)*(mp.euler+mp.log(x)+mp.e1(x))
    assert abs(lhs-rhs)<mp.mpf("1e-37")


if __name__ == "__main__":
    mp.mp.dps=94
    for h in range(9):
        for x in ["0.125","1","3.5"]:
            check(h,mp.mpf(x))
    print("27 finite parts and cross products")
