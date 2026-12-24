from math import comb
from flint import arb,ctx,fmpq


def row(m,a):
    return {l:(-1)**(m-j)*comb(l+m,j)*comb(l-j-1,m-j)
            for j,l in enumerate(range(a,a+2*m+1,2))}


def test(m,a):
    C = row(m,a)
    assert sum(C.values())==4**m
    if a-m>=4:
        A = row(m,a-2)
        B = row(m+1,a-2)
        for l in set(C)|set(A)|set(B):
            assert (3*m+a+1)*C.get(l,0)==(m+1)*B.get(l,0)+(a-m-3)*A.get(l,0)
    y = fmpq(3,4*m**3)
    lhs = sum(fmpq(t,4**m)/(1+y*l*l) for l,t in C.items())
    rhs = 1
    for j,l in enumerate(C):
        rhs *= (1+y*j*j)/(1+y*l*l)
    assert lhs == rhs


def moments(m):
    ctx.prec=12*m+128
    logs=[(c,(arb(l*l)/(4*m**3)).log()/2) for l,c in row(m,m+1).items()]
    x = sum(c*v for c,v in logs)/4**m
    y = sum(c*v*v for c,v in logs)/4**m
    gamma = arb.const_euler()
    print(m,float(x),float(y))
    assert abs(x-gamma/2)<3/m
    assert abs(y-(gamma**2-arb.pi()**2/6)/4)<3/m


if __name__ == '__main__':
    for m in range(1,61):
        for a in range(m+1+m%2,m+16,2):
            test(m,a)
    for m in (10,20,40,80,160,320,640):
        moments(m)
