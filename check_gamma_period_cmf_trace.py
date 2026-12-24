"""Exact Airy root expansions at n=2 t^(-9), d=t^(-6) D."""
from flint import fmpq as Q, fmpq_poly as P
from math import factorial, comb


def root(order):
    beta=P([0,1])
    unit=P([1])
    def add(row,k,value):
        row[k]=row.get(k,P())+value
    def muladd(row,a,b,fac=1):
        for i,x in a.items():
            for j,y in b.items():
                add(row,i+j,x*y*fac)
    phase=[{} for _ in range(order+1)]
    amp=[{} for _ in range(order+1)]
    # exp(v^3/4 - beta*v) is left outside.
    for j in range(2,(order+6)//2+1):
        for l in range(1,2+(order+2)//3):
            k=2*j-6+3*(l-1)
            if 0<k<=order:
                c=(int(l==1)-Q(4,l)*Q(-l,2)**j)/factorial(j)
                add(phase[k],j,c*unit)
    # J / common factor with b=4*a/(1-a)^2, a=t^3 exp(-v*t^2/2).
    for j in range(order//6+1):
        c=Q(1)
        for l in range(j):
            c*=-Q((2*l+1)**2,32*(l+1))
        for l in range(2*j+2):
            for r in range(order//2+1):
                k=6*j+3*l+2*r
                if k>order:
                    break
                val=c*(-1)**l*comb(2*j+1,l)*Q(2*j+1-2*l,4)**r/factorial(r)
                add(amp[k],r,val*unit)
                if k+9<=order:
                    add(amp[k+9],r,-val*Q(j*(j+2),4)*unit)
    assert order<18
    moment=[P(),unit]
    for i in range(3*order+4):
        moment.append(Q(4,3)*(beta*moment[i]-i*moment[i-1]))
    exp=[{0:unit}]
    D=[P() for _ in range(order+5)]
    D[0]=3*unit
    for i in range(3,len(D),3):
        D[i]=2*unit
    D[4]=beta
    for i in range(1,order+1):
        exp.append({})
        for j in range(1,i+1):
            muladd(exp[i],phase[j],exp[i-j],Q(j,i))
        total={}
        for j in range(i+1):
            muladd(total,amp[j],exp[i-j])
        correction=sum((x*moment[k] for k,x in total.items()),P())
        add(phase[i],1,-correction)
        add(exp[i],1,-correction)
        D[i+4]+=correction
    return D


if __name__=='__main__':
    d=root(17)
    first=d[15]
    second=sum((d[i]*d[21-i] for i in range(22)),P())
    print(d[:9])
    print(first,second,first.gcd(second))
    assert first.gcd(second)==1
