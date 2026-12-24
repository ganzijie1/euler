"""Exact kernel product, nonzero output, and valuation tests."""
from fractions import Fraction as F
from math import lcm, prod


def apply(values,p,m):
    for i in range(1,m+1):
        values = [p**(2*i)*b-a for a,b in zip(values,values[1:])]
    return values


def vp(x,p):
    assert x
    n,d = x.numerator,x.denominator
    v = 0
    while n%p==0:
        n //= p
        v += 1
    while d%p==0:
        d //= p
        v -= 1
    return v


def h(n):
    return sum((F(1,i) for i in range(1,n)),F(1,2*n))


def run():
    k,t = 0,0
    for p in (2,3,5,7):
        for m in range(11):
            for z in (F(1,100),F(2),F(41,3)):
                values = [z/(p**(2*i)+z) for i in range(m+1)]
                exact = z**(m+1)*prod(1-F(1,p**(2*i)) for i in range(1,m+1))
                exact /= prod(1+z/p**(2*i) for i in range(m+1))
                assert apply(values,p,m)==[exact]
                k += 1
        for w in ((1,),(2,),(-1,4),(3,-2),(1,2,-1)):
            def y(j):
                return sum(a*h(i*p**j) for i,a in enumerate(w,1))
            if not y(0) or vp(y(0),p)!=0:
                continue
            rows = []
            while len(w)*p**len(rows)<5000:
                rows.append(y(len(rows)))
            for m in range(len(rows)-2):
                for j in range(len(rows)-2-m):
                    data = rows[j:j+m+3]
                    a,b,c = apply(data,p,m)
                    Z = a-2*b+c
                    Q = lcm(*(v.denominator for v in data))
                    assert vp(Z,p)==-j-2 and (Z*Q).denominator==1
                    assert abs(Z*Q)>=p**m
                    t += 1
    print("rational kernels",k,"filtered forms",t)


if __name__=="__main__":
    run()
