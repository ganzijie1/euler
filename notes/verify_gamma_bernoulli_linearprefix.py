from flint import fmpq as F, fmpz
from math import prod, log
from sympy import primerange


def test(X):
    Y=int(X/log(X))
    q=fmpz(1)
    for p in primerange(2,X+1):
        m=p
        while m*p<=X:
            m*=p
        q*=m
    y=F(q//(X+37),q)
    powers=[]
    for p in primerange(2,X+2):
        P=p
        while P<=X+1:
            order=P*(3 if p==2 else 4)
            if order>3*Y:
                powers.append((order,P,p))
            P*=p
    count=0
    cache={}
    for order,P,p in sorted(powers,reverse=True):
        z=P*y
        assert z.q%p
        H=2**((2*X//P).bit_length()-1)
        if p==2:
            base=F(1,P)-F(2,P-2)+F(1,P-4)
            b=1
        else:
            base=F(1,P-1)-F(2,P)+F(1,P+1)
            b=-2
        if H not in cache:
            cache[H]=list(primerange(300*H,600*H))
        js=[j for j in cache[H] if j!=p][:24]
        assert len(js)==24 and max(js)<3*Y//4
        M=prod(js)
        u=(M*int(z.p%p)*pow(b*int(z.q%p),-1,p))%p
        c=[(u*pow(M//j,-1,j))%j for j in js]
        rem=u-sum(a*(M//j) for a,j in zip(c,js))
        assert rem%M==0
        c[0]+=js[0]*(rem//M)
        assert sum(F(a,j) for a,j in zip(c,js))==F(u,M)
        y-=base*F(u,M)
        assert (P*y).p%p==0
        count+=1
    assert all(y.q % P for _,P,_ in powers)
    print(X,Y,count,'OK')


if __name__=='__main__':
    test(300003)
