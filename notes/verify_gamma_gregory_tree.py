from flint import fmpz_poly as Poly
from fractions import Fraction


def order(x):
    x=int(x)
    return (x & -x).bit_length()-1


def rational(a,b):
    if b-a==1:
        return Poly([2**a]),Poly([-a,1])
    j=(a+b)//2
    p,q=rational(a,j)
    r,s=rational(j,b)
    return p*s+q*r,q*s


def search(bits=128):
    m=3*bits+36
    p,q=rational(0,m)
    threshold=m-bits+m-m.bit_count()
    nodes=[(0,p,threshold)]
    for level in range(bits):
        roots=[]
        for a,f,h in nodes:
            v=order(f.content())
            assert v<h
            z=f//(2**v)
            for b in (0,1):
                if z(b)%2==0:
                    g=z(Poly([b,2]))
                    g=Poly([int(x)%(1<<(h-v)) for x in g.coeffs()])
                    roots.append((a+b*2**level,g,h-v))
        nodes=roots
    vals=[]
    for n,_,_ in nodes:
        if n>900:
            vals.append(order(p(n))-order(q(n)))
    print(bits,len(nodes),len(vals),max(vals,default=0))
    assert max(vals,default=0)<m-bits
    u=Fraction()
    for n in range(1,901):
        u=2*u+Fraction(1,n)
        v=order(u.numerator)-order(u.denominator)
        if v*3>=n:
            assert (n,v) in ((3,4),(7,3),(15,5))
        h=max((j-1)//2+order(j) for j in range(1,n+1))
        if v+h>=n:
            assert n==3


if __name__=='__main__':
    for bits in (16,32,64,128):
        search(bits)
