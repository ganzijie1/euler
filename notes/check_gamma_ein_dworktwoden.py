from flint import fmpq
from math import comb, log, lgamma
from sympy import primerange


def tail(n,k,b):
    return fmpq(sum(comb(n,j)*(b-1)**j for j in range(k,n+1)),b**n)


def correction(m):
    a=tail(2*m//5,11*m//50,3)*tail(6*m//25,4*m//25,5)
    return a*sum(fmpq(2,(2*j-1)*3**(2*j-1)) for j in range(1,m//25+1))


def order(x,p):
    v=0
    while x%p==0:
        v+=1
        x//=p
    return v


def check(limit):
    d=[1]
    for j in range(1,limit+1):
        d.append(d[-1]*(2*j-1))
    counts=[0,0,0]
    totals=[]
    for m in range(1,limit+1):
        z=sum((1+fmpq((-1)**k*comb(m,k),d[k]))/k for k in range(1,m+1))+correction(m)
        totals.append(z)
        if m in (100,200,400,800):
            print(m,log(int(z.q))/lgamma(m+1),flush=True)
        for p in primerange(7,m+1):
            q,r=divmod(m,p)
            u=(p+1)//2
            h=order(d[m],p)
            if p**(h-1)<=m or q%p==0 or any(order(q-i,p)>=i for i in range(1,q) if p**i<=q):
                continue
            if r<u:
                assert order(z.q,p)==h+1
                counts[0]+=1
            else:
                x=(2+pow(q,-1,p))*(d[r]//p)+sum((-1)**j*comb(r,j)*(d[r]//d[j])*pow(j,-1,p) for j in range(u,r+1))
                y=(-1)**q*d[m]*z
                assert (int(y.p)*pow(int(y.q%p),-1,p)-x)%p==0
                counts[1+int(x%p==0)]+=1
    print(counts)


if __name__=='__main__':
    check(800)
