from fractions import Fraction as F
from math import comb,prod


def cheb(n):
    polys=[[1],[ -1,2]]
    for _ in range(2,n+1):
        last=polys[-1]
        polys.append([4*x-2*y-z for x,y,z in zip([0]+last,last+[0],polys[-2]+[0,0])])
    return polys


def reduce_power(m,n,d):
    a=m-n
    nodes=[j*(n//d) for j in range(d+1)]
    row=[0]*(n+1)
    for l in range(a+1):
        c=F(comb(2*a,a+l)*(1+(l>0)),4**a)
        if l<=n:
            row[l]+=c
        else:
            for j in nodes:
                row[j]+=c*prod(F(l*l-i*i,j*j-i*i) for i in nodes if i!=j)
    out=[F(0)]*(2*n+1)
    for c,t in zip(row,cheb(n)):
        for j,x in enumerate(t):
            out[n+j]+=c*x
    return out


def integer_round(row,n,d):
    polys=cheb(n)
    for k in range(d+1,n+1):
        coeff=sum(x*comb(i,k) for i,x in enumerate(row[n:]))
        change=(round(coeff)-coeff)*(-1)**k
        if k<=n//8:
            b=n//k
            vec=[F(int(i==0)-x,2*b*b) for i,x in enumerate(polys[b])]
            for _ in range(k):
                prodrow=[0]*(len(vec)+b)
                for i,x in enumerate(vec):
                    for j,y in enumerate(polys[b]):
                        prodrow[i+j]+=x*F(int(j==0)-y,2*b*b)
                if _+1<k:
                    vec=prodrow
        else:
            vec=[(-1)**i*comb(k,i) for i in range(k+1)]
        for j,x in enumerate(vec):
            row[n+j]+=change*x
    return row


if __name__=='__main__':
    for d,n,m in [(2,32,101),(4,48,172),(6,64,432),(8,88,913)]:
        row=reduce_power(m,n,d)
        for k in range(d+1):
            assert sum(x*comb(i,k) for i,x in enumerate(row))==comb(m,k)
        out=integer_round(row.copy(),n,d)
        assert all(x.denominator==1 for x in out)
        for k in range(d+1):
            assert sum(x*comb(i,k) for i,x in enumerate(out))==comb(m,k)
        print(d,n,m,max(abs(int(x)).bit_length() for x in out))
