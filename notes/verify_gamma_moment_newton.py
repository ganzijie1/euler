from flint import fmpq as R,fmpz_poly as Poly
from math import factorial,comb


def check(n):
    x=Poly([0,1])
    m=[2]+[factorial(k-1)+2*factorial(2*k+1)-2*factorial(2*k-1) for k in range(1,n+1)]
    a,b=Poly([1]),x
    y=[R(-2)]
    for i in range(1,2*n):
        a,b=b,x*b-i*i*a
        if i%2:
            y.append(R(-sum(b[2*j]*m[j] for j in range(i//2+2)),b[0]))
    p=Poly([1])
    d=1
    for j in range(1,n+1):
        p*=x+4*(j-1)**2
        d*=(2*j-1)**2
        y=[b-a for a,b in zip(y,y[1:])]
        u=(-1)**(j+1)*sum(p[k]*m[k] for k in range(1,j+1))
        assert y[0]==R(u,d)
        w=factorial(j-1)
        assert u%(2*(w&-w))==w&-w
    print(n)


if __name__=='__main__':
    check(256)
