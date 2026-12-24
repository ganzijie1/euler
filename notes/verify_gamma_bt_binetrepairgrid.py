from fractions import Fraction as F
from math import prod,comb,lcm,gcd,factorial
from verify_gamma_bt_binetunit import v


def check(d,n):
    J=lcm(*range(1,n))
    h=[F(0)]
    s=F(0)
    for i in range(1,n+1):
        s+=F(1,i)
        h.append(s-F(1,2*i))
    u=[h[2*i]-h[i]-h[2]+h[1] for i in range(n//2+1)]
    D=2*d-1
    r=D+v(factorial(D),2)-3*d
    k=v(J,2)
    b=1+2**(k-1)
    w=sum((-1)**(b-i)*comb(d+1,b-i)*i**d*u[i] for i in range(b-d-1,b+1))
    assert v(w,2)==-k and (J*w).denominator==1
    index=0
    last=None
    for a in range(1,n//2-D):
        z=sum((-1)**(D-j)*comb(D,j)*((i*(i+1))//2)**d*(u[i+1]-u[i])
              for j,i in enumerate(range(a,a+D+1)))
        assert z==F((-2)**D*factorial(D),2**(3*d)*prod(2*j+1 for j in range(a,a+D+1)))
        assert (z*J).denominator==1
        if last is not None:
            assert last*(2*a-1)==z*(2*a+2*D+1)
        last=z
        index=gcd(index,(z*J).numerator)
    assert index==2**(k+r) and gcd(index,(J*w).numerator)==1
    print(d,n,k,r,index)


if __name__=='__main__':
    for d in range(4,19,2):
        check(d,32*d)
