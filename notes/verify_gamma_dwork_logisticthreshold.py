from math import comb,log,asinh,sqrt,pi
from flint import fmpq

def cheb(n,b):
    # (b-1)^n T_n(2(x-1)/(b-1)-1) at x=1+4Y
    from flint import fmpz_poly
    u=fmpz_poly([1])
    v=fmpz_poly([1-b,8])
    x=v
    for _ in range(1,n):
        u,v=v,2*x*v-(b-1)**2*u
    t=sum(fmpq.bernoulli(2*j)*(2-4**j)*(-1)**j*int(v[j])/4**j for j in range(n+1))
    return t/(b-1)**n

if __name__=='__main__':
    for c in (.1,.1780127437902841,.25):
        phi=2*asinh(2/(pi*sqrt(c)))-sqrt(pi*pi*c+4)
        for n in (20,40,80,160,320):
            b=1+int(c*n*n)
            val=abs(cheb(n,b))
            lg=log(int(val.p))-log(int(val.q))
            print(c,n,b,round(lg,5),round(lg-n*phi-log(n)/2,5))
