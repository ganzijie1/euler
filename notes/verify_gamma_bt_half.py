from fractions import Fraction as F
from math import comb, prod
from verify_gamma_bt_round import vector
from verify_gamma_bt_glue import columns


def cardinal(r, j, i):
    return prod(F(i*i-4*k*k, 4*(j*j-k*k)) for k in range(r+1) if k!=j)


def verify(n):
    m = n+2
    endpoint = 2**m.bit_length()
    vals = columns(n)
    for j in range(1,n-1):
        if j>n//2:
            row = vector(n,j,endpoint,m)
        else:
            def f(i):
                return (i*i-endpoint**2)*cardinal(n//2,j,i)
            row = []
            for i in range(1,m+1):
                u,v = 4**n*f(i),f(2*i)
                assert u.denominator==v.denominator==1
                row.append((-1)**(i-1)*comb(2*m,m-i)*int(u-v))
        for h in range(1,m+1):
            c = {i:(h*h-i*i)*v for i,v in enumerate(row,1) if i!=h}
            assert not sum(c.values())
            assert not sum(i*i*v for i,v in c.items())
            assert not sum(vals[min(i,h),max(i,h)]*v for i,v in c.items())


if __name__=="__main__":
    for n in range(4,25):
        verify(n)
    print("verified 4 through 24")
