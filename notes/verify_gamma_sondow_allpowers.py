from math import comb,lcm,factorial
from sympy import primerange


def split(x,p):
    count=0
    while x%p==0:
        x//=p
        count+=1
    return count,x


def check(limit):
    D=lcm(*range(1,limit+1))
    H=[0]
    for j in range(1,limit+1):
        H.append(H[-1]+D//j)
    total=nonzero=merged=0
    for n in range(1,limit+1):
        C=comb(2*n,n)
        w=[0]*(n+1)
        c=1
        for j in range(n):
            w[j+1]=w[j]+2*c*c*(H[n-j]-H[j])
            c=c*(n-j)//(j+1)
        for p in primerange(2,2*n+1):
            v,e=split(D,p)
            P=1
            ap=0
            while p*P<=2*n:
                d=P*p
                L,b=divmod(n,P)
                l,h=divmod(L,p)
                t,r=divmod(2*l,p-1)
                E=0 if r else comb(2*l+1+t,t)
                a=sum(w[d-n%d::d])
                ap+=a
                order,unit=split(factorial(L),p)
                num=C*D-d*a
                scale=p**(v+2*order)
                assert num%scale==0
                actual=num//scale*pow(e,-1,p)%p
                predicted=comb(2*b,b)*unit**2*comb(2*h,h)*pow(factorial(h),-2,p)*E%p
                assert actual==predicted,(n,p,P,actual,predicted)
                total+=1
                nonzero+=bool(actual)
                P=d
            power=min(2*(n//P)+1,p-1)
            assert ((P-1)//(p-1)*C*D-P*ap)%p**(power+v)==0
            merged+=1
    print(limit,total,nonzero,merged)


if __name__=='__main__':
    check(500)
