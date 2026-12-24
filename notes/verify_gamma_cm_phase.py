from verify_gamma_cm_pair import pair
from verify_gamma_cm_half import value
from mpmath import mp
mp.dps=650

def real(x):
    return mp.mpf(int(x.p))/int(x.q)

def phi(x):
    a=mp.log(4)
    return -2*mp.re(mp.fsum(mp.gamma(-2j*mp.pi*k/a)*mp.exp(2j*mp.pi*k*x) for k in range(1,14)))/a

def main():
    b=mp.mpf(1)/8
    y=mp.findroot(lambda s: mp.pi*s-b+s*(mp.atan((1+b)/s)-mp.atan(1/s)),b/mp.pi)
    C=(mp.atan(2/y)-mp.atan((1+b)/y))/y
    c=((1+b)**3-1)/3
    for l in range(4,10):
        n=2**l
        m=n//8
        A=pair(n,m)[0]
        S=mp.fsum(real(value(n,m,k)) for k in range(n+m+1,2*n+1))
        h=(mp.euler-real(A))/S
        v=mp.log(n*c,4)
        base=l+v+mp.mpf(1)/2+mp.euler/mp.log(4)
        q=phi(v)
        print(n,*[mp.nstr(t,10) for t in [C*h/n,base+q,q,C*h/n-base-q]])
    for t in [100,200,400]:
        v=mp.log(t,4)
        g=mp.fsum(-mp.expm1(-mp.mpf(t)/4**r) for r in range(140))
        assert abs(g-v-mp.mpf(1)/2-mp.euler/mp.log(4)-phi(v))<mp.mpf('1e-40')

if __name__=='__main__':
    main()
