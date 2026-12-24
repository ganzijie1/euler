from fractions import Fraction as F
from verify_gamma_bt_binetedge import moments


def val(x):
    return (x.numerator & -x.numerator).bit_length() - (x.denominator & -x.denominator).bit_length()


def check(limit):
    c=moments(limit)
    a=[F(1)]
    d=[F(0)]
    last=F(0)
    for n in range(1,limit+1):
        a.append(-a[-1]*n/(2*n+1))
        d.append(n*a[-1]-sum(d[i]*a[n-i] for i in range(1,n)))
        z=n*(1-n)*c[n]/2**n
        if n>=2:
            assert (2*n+1)*z-(n+2)*last==(-1)**(n+1)*(n-1)*d[n]
            assert val(d[n]-(-1)**(n+1))>=(n+1)//2
            assert val(z-1)>=n//2
            if n%8==0:
                assert val(z-1)>val(F(n))
            if n in (2,3,4,8,16,32,64,128,256):
                print(n,val(z-1),val(d[n]-(-1)**(n+1)))
        last=z


if __name__=='__main__':
    check(256)
