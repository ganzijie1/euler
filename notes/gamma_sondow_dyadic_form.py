"""Exact minimum of the three-shift dyadic form, without using gamma."""
from flint import fmpq
from notes.gamma_sondow_project import gauss
from notes.gamma_laguerre_interval import dyadic


def direction(k,slope,delta):
    d = int(slope.q*delta.q)
    x,y = (1,0),(0,1)
    def point(z):
        return (k*(d*z[0]+int(d*slope)*z[1]),int(d*delta)*z[1])
    def dot(v,w):
        return sum(a*b for a,b in zip(point(v),point(w)))
    while True:
        if dot(y,y)<dot(x,x):
            x,y = y,x
        a,b,c = dot(x,x),dot(x,y),dot(y,y)
        if 2*abs(b)<=a:
            assert a*c-b*b==(k*d*int(d*delta))**2
            return x,a<c
        t = (2*b+a)//(2*a)
        y = (y[0]-t*x[0],y[1]-t*x[1])


def check(limit):
    lo,hi = dyadic(5)
    h = fmpq(0)
    values = []
    last = None
    for k in range(1,2**(limit+2)+1):
        h += fmpq(1,k)
        if k & (k-1):
            continue
        values.append(h-fmpq(1,2*k))
        j = len(values)-3
        if j<1:
            continue
        x,y,z = values[-3:]
        scale = 4**j
        slope = (j+1)*x-j*y
        delta = scale*(2*y-x-z)
        assert fmpq(1,32)<delta<fmpq(1,16)
        # Clear a common denominator in the two linear forms.
        t = fmpq(scale,j)
        d = int(t.q*(t*slope).q*delta.q)
        u,v,w = (int(d*a) for a in (t,t*slope,delta))
        a,b,c = gauss(u*u,u*v,v*v+w*w)
        assert a*c-b*b==(u*w)**2
        minimum = fmpq(a,d*d)
        line,unique = direction(2**j,slope,delta)
        p,q = (-line[0],line[1]) if line[1]>0 else (line[0],-line[1])
        error = max(abs(q*lo-p),abs(q*hi-p))
        assert q>0 and error<1/2
        for r in range(1,q):
            m = int(r*lo)
            assert min(r*lo-m,m+1-r*hi)>error
        if last:
            det = abs(last[0]*line[1]-last[1]*line[0])
            print("line",j,line,unique,det)
            if j>=9:
                assert unique and det<=1
            assert q>=abs(last[1]) and (not det or q>abs(last[1]))
        last = line
        if j%3==0:
            print(j,float(minimum),float(delta))


if __name__ == '__main__':
    check(15)
