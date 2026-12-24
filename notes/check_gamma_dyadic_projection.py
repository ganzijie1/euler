"""Small exact tests for the odd-part average, Hodge weights and dyadic rank."""
from math import gcd, lcm
from fractions import Fraction as F
from collections import defaultdict


def psi(x):
    return x%1-F(1,2) if x.denominator>1 else F(0)


def val(x):
    return (x.numerator&-x.numerator).bit_length()-(x.denominator&-x.denominator).bit_length()


def hodge(n,k,w):
    j=w*k%n
    assert gcd(j,n)==1
    return sum(1 if (i*j)%n+j<n else -1 for i in range(1,n-1))


def rank(columns):
    basis={}
    for x in columns:
        while x:
            d=x.bit_length()
            if d in basis:
                x^=basis[d]
            else:
                basis[d]=x
                break
    return len(basis)


def verify(T,coeffs,us):
    odd=lcm(*(x.denominator//(x.denominator&-x.denominator) for x in coeffs))
    Q=T*max(x.denominator&-x.denominator for x in coeffs)
    W=defaultdict(F)
    for x,b in coeffs.items():
        j,P=x.numerator,x.denominator
        if P==1 or P%2==0:
            W[x]+=b
        else:
            p=next(i for i in range(3,P+1,2) if P%i==0)
            W[F(j)]+=F(b,P-P//p)
            W[F(j,p)]-=F(b,P-P//p)
    assert sum(x*b for x,b in W.items())==sum(x*b for x,b in coeffs.items())
    nu=min(val(b) for b in W.values() if b)
    def avg(v,u):
        return sum(b*psi(F((y.numerator*pow(y.denominator,-1,Q)*
                     u*v*Q//T)%Q,Q)) for y,b in W.items() if y.denominator%2==1) if Q==T else sum(
            b*psi(F(((y*(Q//T)).numerator*pow((y*(Q//T)).denominator,-1,Q)*u*v)%Q,Q))
            for y,b in W.items())
    columns=[]
    for u in us:
        for v in [1,5,11]:
            values=[]
            for w in range(v,Q*odd,Q):
                if gcd(w,odd)!=1:
                    continue
                values.append(sum(b*psi(w*u*x/T) for x,b in coeffs.items()))
            assert sum(values)/len(values)==avg(v,u)
        col=0
        for i in range(Q//4):
            v=pow(5,i,Q)
            value=(avg(5*v,u)-5*avg(v,u))/F(2)**nu
            assert value.denominator%2==1
            col|=(value.numerator%2)<<i
        columns.append(col)
    assert rank(columns)==len(us)
    print(T,nu,len(us),rank(columns))


if __name__=="__main__":
    count=0
    for n in range(2,45):
        for k in range(1,n):
            if gcd(k,n)==1:
                for w in range(1,n):
                    if gcd(w,n)==1:
                        assert hodge(n,k,w)==-2*n*psi(F(w*k,n))
                        count+=1
    print("Hodge",count)
    verify(1024,{F(1,2):2,F(1,3):3,F(2,5):-5,F(1):1},[7,11,13,17])
    verify(2048,{F(3,4):4,F(3,5):-5,F(1,9):9,F(1):2,F(2):1},[7,11,13,17])
