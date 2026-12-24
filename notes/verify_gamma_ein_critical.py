"""Compare the signed asymptotic with recurrence values at increasing precision."""
from math import comb
import mpmath as mp


def sequence(r,N):
    g,x,y,z,h,j,k=r*r,-2*r,-2*r,0,mp.mpf(1),0,mp.mpf(1)
    yield g
    for i in range(1,N+1):
        oldh=h
        j=(i*j+i*h/2)/(2*i-1)
        h=(h+j/i)/2
        x=x/2-2*h/i
        z=(2*i*z-i*y/2-4*j)/(2*i-1)
        y=y+(-z/2+2*h-2*k)/i
        g=g+(x-y)/i
        yield g


def samples(digits,indices):
    mp.mp.dps=digits
    data=[]
    for r in (0,1):
        a=list(sequence(r,max(indices)))
        data.append(a)
    result=[]
    for n in indices:
        k=int(mp.nint(mp.sqrt(n)/4))
        b,c=[mp.fsum((-1)**j*comb(k,j)*a[n-j] for j in range(k+1)) for a in data]
        root=b/(b-c)
        scale=mp.sqrt(6*mp.pi)*mp.exp(mp.mpf(1)/8-mp.sqrt(n))/mp.root(n,4)
        result.append((n,k,(-1)**(k+1)*(mp.euler-root)/scale))
    return result


if __name__=='__main__':
    indices=[16*j*j for j in (2,3,5,10,15,20,25,30)]
    a=samples(240,indices)
    b=samples(320,indices)
    for (n,k,v),(_,_,w) in zip(a,b):
        print(n,k,mp.nstr(w,15))
        assert abs(v-w)<mp.mpf('1e-50') and w>0
