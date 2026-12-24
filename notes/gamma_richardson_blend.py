"""Minimum denominator in a closed interval via adjacent Farey bounds."""
from flint import fmpq
from notes.gamma_richardson_wide import approximation


def simplest(x,y,open_right=False):
    assert 0<x<y<1
    a,b,c,d = 0,1,1,1
    while True:
        z = fmpq(a+c,b+d)
        if x<=z and (z<y or (z==y and not open_right)):
            assert b*c-a*d==1 and fmpq(a,b)<x and y<=fmpq(c,d)
            return z
        if z<x:
            k = (int(x.p)*b-int(x.q)*a-1)//(int(x.q)*c-int(x.p)*d)
            a,b = a+k*c,b+k*d
        else:
            k = (int(y.q)*c-int(y.p)*d-int(not open_right))//(int(y.p)*b-int(y.q)*a)
            c,d = c+k*a,d+k*b


if __name__ == '__main__':
    x = approximation(2)[0]
    points = []
    for m in range(2,21):
        y = approximation(m+1)[0]
        z = simplest(x,y,open_right=True)
        assert z==simplest(x,y)
        t = (z-x)/(y-x)
        assert 0<=t<=1 and (1-t)*x+t*y==z
        points.append((int(z.q),int(z.p)))
        if len(points)>=3:
            (a,b),(c,d),(e,f) = points[-3:]
            area = (c-a)*(f-b)-(e-a)*(d-b)
            print(m,c*f-d*e,area)
        x = y
