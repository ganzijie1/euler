from flint import nmod_poly
from math import comb, factorial, isqrt


def verify(p):
    t = nmod_poly([0,1],p)
    h = (p-1)//2
    def D(x):
        return t*x.derivative()
    def nabla(u):
        x,y = u
        return D(x)-y,D(y)-t*t*x
    def pair(sign):
        x = nmod_poly([comb(h,j)*(sign*2)**j*pow(factorial(j),-1,p)%p
                       for j in range(h+1)],p)
        y = D(x)+sign*t*x
        v = (x,y)
        assert nabla(v)==(-sign*t*x,-sign*t*y)
        w = nabla(v)
        for _ in range(p-1):
            w = nabla(w)
        assert tuple(a-b for a,b in zip(w,nabla(v)))==(-sign*t**p*x,-sign*t**p*y)
        return v
    x,y = pair(1)
    z,w = pair(-1)
    assert x*w-y*z==2*t**p


if __name__ == "__main__":
    primes = [p for p in range(3,258,2) if all(p%j for j in range(2,isqrt(p)+1))]
    for p in primes:
        verify(p)
    print(len(primes), "odd primes through", primes[-1])
