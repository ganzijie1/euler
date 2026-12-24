"""Evaluate two-step rational roots with two independent working precisions."""
import mpmath as mp
from math import comb


def samples(digits,ks):
    mp.mp.dps=digits
    ends={8*k*k+k:k for k in ks}
    out={}
    for r in (0,1):
        x,y,z,h,j,p=-2*r,-2*r,0,mp.mpf(1),0,mp.mpf(1)
        a=[mp.mpf(r*r)]
        for m in range(1,max(ends)+1):
            p=-p
            j=m*h/(2*m-1)
            h=j/(2*m)
            x=2*(p-h)/m
            z=(m*z-m*y/2-2*j)/(m-mp.mpf('0.5'))
            y=y+(-z/2+2*h-2)/m
            a.append(a[-1]+(x-y)/m)
            if m in ends:
                k=ends[m]
                out[r,k]=mp.fsum((-1)**i*comb(k,i)*a[m-2*i] for i in range(k+1))
    for k in ks:
        b=out[0,k]
        z=b/(b-out[1,k])
        N=8*k*k
        scale=mp.sqrt(3*mp.sqrt(2)*mp.pi)*mp.exp(mp.mpf(1)/8-mp.sqrt(2*N))/mp.root(N,4)
        yield (-1)**(k+1)*(mp.euler-z)/scale

if __name__=='__main__':
    ks=[3,4,7,10,15,20,25,30]
    for k,x,y in zip(ks,list(samples(220,ks)),list(samples(300,ks))):
        print(k,mp.nstr(y,16))
        assert abs(x-y)<mp.mpf('1e-60') and y>0
